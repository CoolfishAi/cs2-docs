"""Evaluate hybrid RRF, BGE and the original character-bigram TF-IDF baseline."""
import argparse
from functools import lru_cache
from pathlib import Path
import sys

import yaml

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.retrieval import (Encoder, FUSION, MODEL, REVISION, ROOT, Tfidf, hybrid_ranking,
                       load_corpus, load_or_build_index, semantic_ranking, sha256, write_json)

QUESTIONS = ROOT / "data" / "eval" / "questions.yaml"
REPORT = ROOT / "build" / "retrieval_eval.json"
GRADE_FIELDS = {"single": "first_hit_rank", "multi": "multi_hit_rank", "boundary": "evidence_hit_rank"}


def jointly_coverable(matches, required, k):
    """Can at most k distinct chunks supply all terms? Inputs are small keyword sets."""
    choices = set(matches) - {frozenset()}
    reached = {frozenset()}
    for _ in range(min(k, len(required))):
        combined = {a | b for a in reached for b in choices}
        if required in combined:
            return True
        if combined <= reached:
            break
        reached.update(combined)
    return False


def score_top(top, matches, required, eligible):
    seen = set()
    single = multi = evidence = None
    for rank, i in enumerate(top, 1):
        if matches[i] == required:
            single = single or rank
            if i in eligible:
                evidence = evidence or rank
        seen.update(matches[i])
        if seen == required:
            multi = multi or rank
    return {"first_hit_rank": single, "multi_hit_rank": multi, "evidence_hit_rank": evidence}


def main():
    parser = argparse.ArgumentParser(description="按同一语料、题集与关键词规则评测检索器")
    parser.add_argument("k", nargs="?", default=3, type=int)
    parser.add_argument("--backend", choices=["all", "both", "bge", "tfidf", "hybrid"], default="all",
                        help="all 评测三路；both 保留历史 BGE / TF-IDF 双路评测")
    parser.add_argument("--report", type=Path, help="详细 JSON 输出路径（all / both 默认输出到 build/）")
    args = parser.parse_args()
    if args.k < 1:
        parser.error("k 必须大于零")
    documents, corpus_hash = load_corpus()
    question_text = QUESTIONS.read_text(encoding="utf-8")
    questions = yaml.safe_load(question_text)["questions"]
    if not questions:
        parser.error("评测题集为空")
    backends = {"all": ("tfidf", "bge", "hybrid"), "both": ("tfidf", "bge")}.get(args.backend, (args.backend,))
    needs_lexical = args.backend != "bge"
    needs_vectors = args.backend != "tfidf"
    if needs_lexical:
        tfidf = Tfidf(documents)
    if needs_vectors:
        get_encoder = lru_cache(maxsize=1)(Encoder)
        vectors = load_or_build_index(documents, corpus_hash, get_encoder)

    rows = []
    contents = [doc["text"].lower() for doc in documents]
    corpus_pages = [doc["meta"]["path"].partition("#")[0] for doc in documents]
    for question in questions:
        keywords = [str(k).lower() for k in question["must"]]
        required = frozenset(keywords)
        if not required or "" in required:
            raise ValueError(f"Empty keywords: {question['q']}")
        matches = [frozenset(k for k in required if k in text) for text in contents]
        kind = question.get("kind", "single")
        if kind not in GRADE_FIELDS:
            raise ValueError(f"Unknown evaluation kind {kind!r}: {question['q']}")
        pages = question.get("evidence_pages", [])
        if (kind == "boundary") != bool(pages):
            raise ValueError(f"Only boundary questions require evidence_pages: {question['q']}")
        if set(pages).difference(corpus_pages):
            raise ValueError(f"Unknown evidence page: {question['q']}")
        eligible = {i for i, page in enumerate(corpus_pages) if page in pages}
        coverable = required in matches
        task_coverable = coverable
        if kind == "multi":
            task_coverable = coverable or jointly_coverable(matches, required, args.k)
        elif kind == "boundary":
            task_coverable = any(matches[i] == required for i in eligible)
        row = {"q": question["q"], "must": keywords, "kind": kind, "coverable": coverable,
               "task_coverable": task_coverable}
        if pages:
            row["evidence_pages"] = pages
        rankings = {}
        if needs_lexical:
            rankings["tfidf"] = tfidf.rank(question["q"])
        if needs_vectors:
            rankings["bge"] = semantic_ranking(question["q"], get_encoder(), vectors)
        if "hybrid" in backends:
            rankings["hybrid"] = hybrid_ranking(rankings["bge"], rankings["tfidf"])
        for backend in backends:
            top = [i for i, score in rankings[backend][:args.k]]
            score = score_top(top, matches, required, eligible)
            score["task_hit_rank"] = score[GRADE_FIELDS[kind]]
            if kind != "boundary":
                del score["evidence_hit_rank"]
            row[backend] = {**score, "top_ids": [documents[i]["id"] for i in top]}
        rows.append(row)

    total = len(rows)
    coverable = sum(row["coverable"] for row in rows)
    report = {"question_count": total, "document_count": len(documents), "k": args.k,
              "coverable": coverable, "task_coverable": sum(r["task_coverable"] for r in rows),
              "corpus_sha256": corpus_hash,
              "questions_sha256": sha256(question_text.encode("utf-8")),
              "relevance_rule": "A single chunk's text contains every must keyword (case-insensitive substring).",
              "metrics": {}, "results": rows}
    report["task_rule"] = ("single: all terms in one chunk; multi: every term in at least one of the first k "
                           "chunks; boundary: all terms in one chunk from a listed evidence page.")
    if needs_vectors:
        report["model"] = MODEL
        report["revision"] = REVISION
    print(f"questions={total}  chunks={len(documents)}  single_coverable={coverable}/{total}  "
          f"task_coverable={report['task_coverable']}/{total}")
    if "hybrid" in backends:
        report["fusion"] = FUSION
    for backend in backends:
        ranks = [row[backend]["first_hit_rank"] for row in rows]
        hits = sum(rank is not None for rank in ranks)
        hit1 = ranks.count(1)
        mrr = sum(1 / rank for rank in ranks if rank) / total
        report["metrics"][backend] = {"hit_at_1": hit1, "hit_at_k": hits,
                                      "hit_rate_at_k": hits / total, "mrr_at_k": mrr}
        multi_hits = sum(bool(r[backend]["multi_hit_rank"]) for r in rows)
        by_kind = {}
        for kind in ("single", "multi", "boundary"):
            group = [r for r in rows if r["kind"] == kind]
            by_kind[kind] = {"count": len(group), "hits": sum(bool(r[backend]["task_hit_rank"]) for r in group)}
        report["metrics"][backend].update(multi_hit_at_k=multi_hits, multi_hit_rate_at_k=multi_hits / total,
                                           by_kind=by_kind)
        print(f"{backend:5}  hit@1={hit1}/{total}  hit@{args.k}={hits}/{total} "
              f"({hits / total:.1%})  MRR@{args.k}={mrr:.4f}")
        print(f"       multi_hit@{args.k}={multi_hits}/{total}  task groups: {by_kind}")
        for row in rows:
            if row[backend]["task_hit_rank"] is None:
                print("  MISS", row["q"], "|", "语料可覆盖" if row["task_coverable"] else "语料缺少所需证据",
                      "|", ", ".join(row[backend]["top_ids"]))
    if "hybrid" in backends and "bge" in backends:
        report["hybrid_vs_bge"] = {
            "recovered": [r["q"] for r in rows if r["hybrid"]["first_hit_rank"] and not r["bge"]["first_hit_rank"]],
            "new_misses": [r["q"] for r in rows if r["bge"]["first_hit_rank"] and not r["hybrid"]["first_hit_rank"]],
        }
    report_path = args.report or (REPORT if args.backend in ("all", "both") else None)
    if report_path:
        write_json(report_path, report, indent=2)
        print(f"Report: {report_path}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
