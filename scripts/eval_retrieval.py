"""Evaluate BGE against the original character-bigram TF-IDF baseline."""
import argparse
from collections import Counter
from functools import lru_cache
import math
from pathlib import Path
import sys

import yaml

from retrieval import (Encoder, MODEL, REVISION, ROOT, load_corpus, load_or_build_index,
                       semantic_ranking, sha256, write_json)

QUESTIONS = ROOT / "data" / "eval" / "questions.yaml"
REPORT = ROOT / "build" / "retrieval_eval.json"


def grams(text):
    compact = "".join(text.lower().split())
    return Counter(compact[i:i + 2] for i in range(len(compact) - 1))


class Tfidf:
    def __init__(self, documents):
        counts = [grams(d["title"] + d["text"]) for d in documents]
        frequencies = Counter(g for document in counts for g in document)
        self.idf = {g: math.log((len(counts) + 1) / (n + 1)) + 1 for g, n in frequencies.items()}
        self.vectors = [self.vector(c) for c in counts]

    def vector(self, counts):
        weights = {g: (1 + math.log(n)) * self.idf.get(g, 1) for g, n in counts.items()}
        length = math.sqrt(sum(w * w for w in weights.values())) or 1
        return {g: w / length for g, w in weights.items()}

    def rank(self, query):
        qvec = self.vector(grams(query))
        # The original baseline favored the later row for exact score ties.
        scores = [(sum(w * doc.get(g, 0) for g, w in qvec.items()), i)
                  for i, doc in enumerate(self.vectors)]
        return [i for score, i in sorted(scores, reverse=True)]


def main():
    parser = argparse.ArgumentParser(description="按同一语料、题集与关键词规则评测检索器")
    parser.add_argument("k", nargs="?", default=3, type=int)
    parser.add_argument("--backend", choices=["both", "bge", "tfidf"], default="both")
    parser.add_argument("--report", type=Path, help="详细 JSON 输出路径（两个检索器一起评测时默认输出到 build/）")
    args = parser.parse_args()
    if args.k < 1:
        parser.error("k 必须大于零")
    documents, corpus_hash = load_corpus()
    question_text = QUESTIONS.read_text(encoding="utf-8")
    questions = yaml.safe_load(question_text)["questions"]
    if not questions:
        parser.error("评测题集为空")
    rankers = {}
    if args.backend in ("both", "tfidf"):
        rankers["tfidf"] = Tfidf(documents).rank
    if args.backend in ("both", "bge"):
        get_encoder = lru_cache(maxsize=1)(Encoder)
        vectors = load_or_build_index(documents, corpus_hash, get_encoder)
        rankers["bge"] = lambda q: [i for i, score in semantic_ranking(q, get_encoder(), vectors)]

    rows = []
    contents = [doc["text"].lower() for doc in documents]
    for question in questions:
        keywords = [str(k).lower() for k in question["must"]]
        relevant = {i for i, text in enumerate(contents) if all(k in text for k in keywords)}
        row = {"q": question["q"], "must": keywords, "coverable": bool(relevant)}
        for backend, rank in rankers.items():
            top = rank(question["q"])[:args.k]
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
    if "bge" in rankers:
        report["model"] = MODEL
        report["revision"] = REVISION
    print(f"questions={total}  chunks={len(documents)}  coverable={coverable}/{total}")
    for backend in rankers:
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
    report_path = args.report or (REPORT if args.backend == "both" else None)
    if report_path:
        write_json(report_path, report, indent=2)
        print(f"Report: {report_path}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
