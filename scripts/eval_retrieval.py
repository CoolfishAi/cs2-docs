"""Evaluate hybrid RRF, BGE and the original character-bigram TF-IDF baseline."""
import argparse
from functools import lru_cache
from pathlib import Path
import sys

import yaml

from retrieval import (Encoder, FUSION, MODEL, REVISION, ROOT, Tfidf, hybrid_ranking,
                       load_corpus, load_or_build_index, semantic_ranking, sha256, write_json)

QUESTIONS = ROOT / "data" / "eval" / "questions.yaml"
REPORT = ROOT / "build" / "retrieval_eval.json"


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
    for question in questions:
        keywords = [str(k).lower() for k in question["must"]]
        relevant = {i for i, text in enumerate(contents) if all(k in text for k in keywords)}
        row = {"q": question["q"], "must": keywords, "coverable": bool(relevant)}
        rankings = {}
        if needs_lexical:
            rankings["tfidf"] = tfidf.rank(question["q"])
        if needs_vectors:
            rankings["bge"] = semantic_ranking(question["q"], get_encoder(), vectors)
        if "hybrid" in backends:
            rankings["hybrid"] = hybrid_ranking(rankings["bge"], rankings["tfidf"])
        for backend in backends:
            top = [i for i, score in rankings[backend][:args.k]]
            first_hit = next((n for n, i in enumerate(top, 1) if i in relevant), None)
            row[backend] = {"first_hit_rank": first_hit, "top_ids": [documents[i]["id"] for i in top]}
        rows.append(row)

    total = len(rows)
    coverable = sum(row["coverable"] for row in rows)
    report = {"question_count": total, "document_count": len(documents), "k": args.k,
              "coverable": coverable, "corpus_sha256": corpus_hash,
              "questions_sha256": sha256(question_text.encode("utf-8")),
              "relevance_rule": "A single chunk's text contains every must keyword (case-insensitive substring).",
              "metrics": {}, "results": rows}
    if needs_vectors:
        report["model"] = MODEL
        report["revision"] = REVISION
    print(f"questions={total}  chunks={len(documents)}  coverable={coverable}/{total}")
    if "hybrid" in backends:
        report["fusion"] = FUSION
    for backend in backends:
        ranks = [row[backend]["first_hit_rank"] for row in rows]
        hits = sum(rank is not None for rank in ranks)
        hit1 = ranks.count(1)
        mrr = sum(1 / rank for rank in ranks if rank) / total
        report["metrics"][backend] = {"hit_at_1": hit1, "hit_at_k": hits,
                                      "hit_rate_at_k": hits / total, "mrr_at_k": mrr}
        print(f"{backend:5}  hit@1={hit1}/{total}  hit@{args.k}={hits}/{total} "
              f"({hits / total:.1%})  MRR@{args.k}={mrr:.4f}")
        for row in rows:
            if row[backend]["first_hit_rank"] is None:
                print("  MISS", row["q"], "|", "语料可覆盖" if row["coverable"] else "语料缺关键词",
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
