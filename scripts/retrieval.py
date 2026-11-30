"""Shared BGE encoder, portable index and hybrid retrieval."""
import base64
from collections import Counter
import hashlib
import json
import math
import os
import shutil
import tempfile
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
CORPUS = ROOT / "build" / "corpus.jsonl"
INDEX = ROOT / "build" / "retrieval" / "index.json"
MODEL = "Xenova/bge-small-zh-v1.5"
REVISION = "75c43b069aac4d136ba6bc1122f995fedcfd2781"
QUERY_PREFIX = "为这个句子生成表示以用于检索相关文章："
DIMENSIONS = 512
FUSION = {"method": "rrf", "rank_constant": 10}
MODEL_FILES = {
    "onnx/model_quantized.onnx": "15b717c382bcb518ba457b93ea6850ede7f4f1cd8937454aa06972366cd19bcc",
    "tokenizer.json": "48cea5d44424912a6fd1ea647bf4fe50b55ab8b1e5879c3275f80e339e8fae26",
    "config.json": "d4193ead3a810fd694fa8a31d7fc72fbaebc0668b603e398734bf2f6538ff42f",
    "tokenizer_config.json": "e6f3b96db926a37d4039995fbf5ad17de158dfb8f6343d607e4dbaad18d75f5a",
    "special_tokens_map.json": "b6d346be366a7d1d48332dbc9fdf3bf8960b5d879522b7799ddba59e76237ee3",
}


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def ensure_model():
    """Return a verified, browser-compatible local model tree (no ML imports)."""
    cache = Path(os.environ.get("CS2_MODEL_CACHE", Path.home() / ".cache" / "cs2-docs"))
    directory = cache / REVISION
    for name, expected in MODEL_FILES.items():
        path = directory / name
        if path.is_file() and sha256(path.read_bytes()) == expected:
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
            temporary = Path(f.name)
        try:
            url = f"https://huggingface.co/{MODEL}/resolve/{REVISION}/{name}"
            with urlopen(url, timeout=90) as response, temporary.open("wb") as output:
                shutil.copyfileobj(response, output)
            if sha256(temporary.read_bytes()) != expected:
                raise ValueError(f"模型文件校验失败: {name}")
            os.replace(temporary, path)
        finally:
            temporary.unlink(missing_ok=True)
    return directory


class Encoder:
    def __init__(self):
        import onnxruntime as ort
        from tokenizers import Tokenizer

        directory = ensure_model()
        self.tokenizer = Tokenizer.from_file(str(directory / "tokenizer.json"))
        self.tokenizer.enable_truncation(max_length=512)
        self.tokenizer.no_padding()
        options = ort.SessionOptions()
        options.intra_op_num_threads = min(4, os.cpu_count() or 1)
        self.session = ort.InferenceSession(str(directory / "onnx/model_quantized.onnx"),
                                            sess_options=options, providers=["CPUExecutionProvider"])

    def encode(self, text):
        import numpy as np

        # This Chinese tokenizer maps many uppercase game names (AWP, FACEIT) to [UNK].
        tokens = self.tokenizer.encode(text.lower())
        inputs = {name: np.asarray([values], dtype=np.int64) for name, values in
                  (("input_ids", tokens.ids), ("attention_mask", tokens.attention_mask),
                   ("token_type_ids", tokens.type_ids))}
        vector = self.session.run(["last_hidden_state"], inputs)[0][0, 0]
        return vector / np.linalg.norm(vector)


def load_corpus(path=CORPUS):
    # Normalize platform line endings so the same checkout can reuse an index on Linux CI.
    content = path.read_text(encoding="utf-8")
    documents = [json.loads(line) for line in content.split("\n") if line.strip()]
    if not documents:
        raise ValueError("语料为空，请先运行 python scripts/build.py")
    return documents, sha256(content.encode("utf-8"))


def write_json(path, value, *, indent=None):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as file:
        temporary = Path(file.name)
    try:
        separators = (",", ":") if indent is None else None
        temporary.write_text(json.dumps(value, ensure_ascii=False, indent=indent, separators=separators) + "\n",
                             encoding="utf-8", newline="\n")
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)


def load_or_build_index(documents, corpus_hash, get_encoder, path=INDEX):
    import numpy as np

    metadata = {
        "schema_version": 1, "model": MODEL, "revision": REVISION, "query_prefix": QUERY_PREFIX,
        "dimensions": DIMENSIONS, "corpus_sha256": corpus_hash, "lowercase": True,
        "encoding": "title + newline + text; CLS; L2; 512 tokens; q8",
    }
    if path.is_file():
        try:
            index = json.loads(path.read_text(encoding="utf-8"))
            if all(index[k] == v for k, v in metadata.items()) and index["documents"] == documents:
                raw = base64.b64decode(index["vectors_f32le"], validate=True)
                if sha256(raw) == index["vectors_sha256"]:
                    vectors = np.frombuffer(raw, dtype="<f4").reshape(len(documents), DIMENSIONS)
                    if index.get("fusion") != FUSION:
                        write_json(path, {**index, "fusion": FUSION})
                    return vectors
        except (ValueError, TypeError, KeyError):
            pass
    encoder = get_encoder()
    vectors = np.stack([encoder.encode(doc["title"] + "\n" + doc["text"]) for doc in documents])
    raw = vectors.astype("<f4", copy=False).tobytes()
    write_json(path, {**metadata, "fusion": FUSION, "documents": documents, "vectors_sha256": sha256(raw),
                      "vectors_f32le": base64.b64encode(raw).decode("ascii")})
    return vectors


def semantic_ranking(query, encoder, vectors):
    import numpy as np

    scores = vectors @ encoder.encode(QUERY_PREFIX + query.strip())
    order = np.argsort(-scores, kind="stable")
    return [(int(i), float(scores[i])) for i in order]


def grams(text):
    compact = "".join(text.lower().split())
    return Counter(compact[i:i + 2] for i in range(len(compact) - 1))


class Tfidf:
    """Original character-bigram cosine baseline, including its tie ordering."""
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
        scores = [(sum(w * doc.get(g, 0) for g, w in qvec.items()), i)
                  for i, doc in enumerate(self.vectors)]
        return [(i, score) for score, i in sorted(scores, reverse=True)]


def hybrid_ranking(dense, lexical):
    """Equal-weight reciprocal rank fusion; zero lexical overlap casts no vote."""
    constant = FUSION["rank_constant"]
    scores = {i: 1 / (constant + rank) for rank, (i, _) in enumerate(dense, 1)}
    for rank, (i, similarity) in enumerate(lexical, 1):
        if similarity <= 0:
            break
        scores[i] += 1 / (constant + rank)
    # Dict order follows the dense ranking, so exact ties keep the semantic order.
    return sorted(scores.items(), key=lambda item: item[1], reverse=True)
