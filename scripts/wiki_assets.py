"""MkDocs post-build hook: publish a corpus-matched index and same-origin browser inference."""
import base64
import hashlib
import os
from pathlib import Path
import shutil
import sys
import tarfile
import tempfile
from urllib.request import urlopen

from mkdocs.utils import get_relative_url

sys.path.insert(0, str(Path(__file__).resolve().parent))
from retrieval import Encoder, INDEX, MODEL_FILES, REVISION, ROOT, ensure_model, load_corpus, load_or_build_index

PACKAGE = "transformers-2.17.2.tgz"
INTEGRITY = "lZmHqzrVIkSvZdKZEx7IYY51TK0WDrC8eR0c5IMnBsO8di8are1zzw8BlLhyO2TklZKLN5UffNGs1IJwT6oOqQ=="


def verified(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha512").digest() == base64.b64decode(INTEGRITY)


def runtime_archive():
    cache = Path(os.environ.get("CS2_MODEL_CACHE", Path.home() / ".cache/cs2-docs")) / "web"
    cache.mkdir(parents=True, exist_ok=True)
    archive = cache / PACKAGE
    if archive.exists() and verified(archive):
        return archive
    with tempfile.NamedTemporaryFile(dir=cache, delete=False) as f:
        temporary = Path(f.name)
    try:
        url = f"https://registry.npmjs.org/@xenova/transformers/-/{PACKAGE}"
        with urlopen(url, timeout=90) as source, temporary.open("wb") as target:
            shutil.copyfileobj(source, target)
        if not verified(temporary):
            raise ValueError("Transformers.js archive checksum mismatch")
        os.replace(temporary, archive)
    finally:
        temporary.unlink(missing_ok=True)
    return archive


def on_page_content(html, page, config, files):
    if page.file.src_uri == "reference/weapons.md":
        script = get_relative_url("assets/reading/weapon-comparison.js", page.url)
        return f'{html}\n<script defer src="{script}"></script>'
    return html


def on_post_build(config):
    reading = Path(config.site_dir, "assets/reading")
    reading.mkdir(parents=True, exist_ok=True)
    for name in ("reading.css", "mermaid.js", "weapon-comparison.js"):
        shutil.copyfile(ROOT / "wiki" / name, reading / name)
    docs, corpus_hash = load_corpus()
    load_or_build_index(docs, corpus_hash, Encoder)
    dest = Path(config.site_dir, "assets/semantic")
    dest.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(INDEX, dest / "index.json")
    for name in ("worker.js", "ranking.js", "search.js", "search.css"):
        shutil.copyfile(ROOT / "wiki" / name, dest / name)
    shutil.copytree(ROOT / "wiki/licenses", dest / "licenses", dirs_exist_ok=True)
    model = ensure_model()
    for name in MODEL_FILES:
        target = dest / REVISION / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(model / name, target)
    with tarfile.open(runtime_archive(), "r:gz") as archive:
        for member in ("LICENSE", "dist/transformers.min.js", "dist/ort-wasm.wasm", "dist/ort-wasm-simd.wasm"):
            with archive.extractfile(f"package/{member}") as source, (dest / Path(member).name).open("wb") as target:
                shutil.copyfileobj(source, target)
