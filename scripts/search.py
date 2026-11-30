"""Build the portable BGE index or search it from the command line."""
import argparse
from functools import lru_cache
import json
import sys

from retrieval import Encoder, INDEX, load_corpus, load_or_build_index, semantic_ranking


def main():
    parser = argparse.ArgumentParser(description="用中文 BGE 向量检索 CS2 知识片段")
    parser.add_argument("query", nargs="?", help="自然语言问题")
    parser.add_argument("-k", type=int, default=3, help="返回片段数量")
    parser.add_argument("--build-index", action="store_true", help="生成或校验可发布的静态索引")
    parser.add_argument("--json", action="store_true", help="以 JSON 输出命中片段及余弦相似度")
    args = parser.parse_args()
    if not args.build_index and not (args.query and args.query.strip()):
        parser.error("请输入问题或指定 --build-index")
    if args.k < 1:
        parser.error("k 必须大于零")
    docs, corpus_hash = load_corpus()
    get_encoder = lru_cache(maxsize=1)(Encoder)
    vectors = load_or_build_index(docs, corpus_hash, get_encoder)
    if not (args.query and args.query.strip()):
        print(f"{len(docs)} 个片段 × {vectors.shape[1]} 维: {INDEX}")
        return
    matches = semantic_ranking(args.query, get_encoder(), vectors)[:args.k]
    results = [dict(docs[i], score=score) for i, score in matches]
    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
        return
    for rank, row in enumerate(results, 1):
        print(f"{rank}. {row['title']}  [{row['id']}]  {row['score']:.4f}\n{row['text']}\n")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
