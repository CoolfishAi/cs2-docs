"""Retrieval baseline eval (no external deps): char-bigram TF-IDF over build/corpus.jsonl.
Usage: python scripts/eval_retrieval.py [k]
A question is 'hit@k' if ANY of the top-k chunks contains ALL `must` keywords.
Also reports 'coverable' = whether ANY chunk in the corpus contains all keywords
(if False, the knowledge is missing -> fix content, not retrieval)."""
import os, sys, json, math, yaml
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = int(sys.argv[1]) if len(sys.argv) > 1 else 3
corpus = [json.loads(l) for l in open(os.path.join(ROOT, "build", "corpus.jsonl"), encoding="utf-8")]
qs = yaml.safe_load(open(os.path.join(ROOT, "data", "eval", "questions.yaml"), encoding="utf-8"))["questions"]
for _q in qs: _q["must"] = [str(m) for m in _q["must"]]

def grams(s):
    s = "".join(s.lower().split())
    return [s[i:i+2] for i in range(len(s) - 1)]
docs = [Counter(grams(c["title"] + c["text"])) for c in corpus]
df = Counter(g for d in docs for g in d)
N = len(docs)
idf = {g: math.log((N + 1) / (n + 1)) + 1 for g, n in df.items()}
def vec(c):
    v = {g: (1 + math.log(t)) * idf.get(g, 1) for g, t in c.items()}
    n = math.sqrt(sum(x * x for x in v.values())) or 1
    return {g: x / n for g, x in v.items()}
dvecs = [vec(d) for d in docs]

hits = cov = 0
fails = []
for q in qs:
    qv = vec(Counter(grams(q["q"])))
    scores = sorted(((sum(w * dv.get(g, 0) for g, w in qv.items()), i) for i, dv in enumerate(dvecs)), reverse=True)[:K]
    ok = any(all(k.lower() in corpus[i]["text"].lower() for k in q["must"]) for _, i in scores)
    coverable = any(all(k.lower() in c["text"].lower() for k in q["must"]) for c in corpus)
    hits += ok; cov += coverable
    if not ok:
        fails.append((q["q"], coverable, [corpus[i]["id"] for _, i in scores]))
print(f"questions={len(qs)}  coverable={cov}/{len(qs)}  hit@{K}={hits}/{len(qs)} ({hits/len(qs):.0%})")
for f in fails:
    print("MISS:", f[0], "| 语料里有答案" if f[1] else "| ❌语料缺失关键词", "| top:", f[2])

