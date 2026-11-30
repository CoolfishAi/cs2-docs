"""Local stdio tools for the CS2 corpus and its structured reference data."""
from functools import cache
import json
from pathlib import Path
import re
from typing import Annotated, Any
import unicodedata

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from pydantic import Field, StringConstraints, validate_call
import yaml

if __package__:
    from . import retrieval
else:
    import retrieval


ROOT = Path(__file__).resolve().parents[1]
server = MCPServer("cs2-kb")
Query = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
TopK = Annotated[int, Field(strict=True, ge=1, le=20)]
RankingLimit = Annotated[int, Field(strict=True, ge=1, le=30)]
ADDRESS = re.compile(r"https?://[^\s，。；、（）]+|(?:[a-z0-9-]+\.)+[a-z]{2,}(?:/[^\s，。；、（）]*)?", re.I)


@cache
def dataset(filename):
    path = ROOT / "data" / filename
    with path.open(encoding="utf-8") as stream:
        return json.load(stream) if path.suffix == ".json" else yaml.safe_load(stream)


def normalized(value):
    return re.sub(r"[\s_-]+", "", unicodedata.normalize("NFKC", value).casefold())


def matching_rows(query, rows):
    """Use exact matches first, retaining all ambiguous partial matches."""
    key = normalized(query)
    if not key:
        raise ToolError("请输入名称或条目 ID。")
    exact, partial = [], []
    for row in rows:
        names = [row["name"], row.get("zh_name", ""), *row.get("aliases", [])]
        names = [normalized(name) for name in names if name]
        identifier = normalized(row["id"])
        if key in names or key == identifier or key == normalized(row["id"].partition("-")[2]):
            exact.append(row)
        elif any(key in name for name in names):
            partial.append(row)
    return exact or partial


@server.tool()
@validate_call
def lookup_weapon(name: Query) -> dict[str, Any]:
    """按中英文名称或 ID 查 CS2 游戏内武器、投掷物、装备的数值和来源。"""
    data = dataset("weapons.yaml")
    rows = [row for group in ("weapons", "grenades", "gear") for row in data[group]]
    return {"source_path": "data/weapons.yaml", "as_of": data["as_of"], "sources": data["sources"],
            "note": data["note"], "results": matching_rows(name, rows)}


@server.tool()
@validate_call
def lookup_map_callouts(map_name: Query) -> dict[str, Any]:
    """按地图中英文名、地图 ID 或 de_ 名称查游戏报点，包括中英对照与俗称。"""
    data = dataset("maps.yaml")
    rows = matching_rows(map_name.casefold().removeprefix("de_"), data["maps"])
    return {"source_path": "data/maps.yaml", "as_of": data["as_of"], "sources": data["sources"],
            "note": data["note"], "results": rows}


@server.tool()
@validate_call
def get_vrs_ranking(region: Query = "global", limit: RankingLimit = 10) -> dict[str, Any]:
    """查本地 Valve 排名快照。赛区可选 global、europe、americas、asia，条数为 1–30。"""
    data = dataset("vrs.json")
    region = region.casefold()
    if region not in data["standings"]:
        raise ToolError("可用赛区为 " + "、".join(data["standings"]))
    snapshot = data["standings"][region]
    return {"source_path": "data/vrs.json", "as_of": data["as_of"], "sources": [snapshot["source_url"]],
            "source_commit": data["source_commit"], "region": region, "total": snapshot["total"],
            "results": snapshot["teams"][:limit]}


@cache
def resources_by_id():
    return {row["id"]: row for row in dataset("resources.yaml")["resources"]}


def risky_summary(row):
    # Only reviewed risk text and identifiers may cross this boundary. Even
    # display names can be live domains; aliases, review URLs and promos stay local.
    return {"id": row["id"], "taxonomy": "risky", "name": ADDRESS.sub("高风险资源", row["name"]),
            "risk": ADDRESS.sub("（地址已省略）", row["risk"]), "review": row["review"],
            "as_of": ADDRESS.sub("（地址已省略）", row.get("as_of") or "")}


@server.tool()
@validate_call
def lookup_resource(query: Query) -> dict[str, Any]:
    """按名称、别名或 ID 查资源及其核验口径。高风险条目仅提供生态记录与风险提示。"""
    rows = matching_rows(query, resources_by_id().values())
    return {"source_path": "data/resources.yaml", "results": [
        risky_summary(row) if row["taxonomy"] == "risky" else row for row in rows]}


@cache
def search_index():
    try:
        docs, digest = retrieval.load_corpus()
    except FileNotFoundError as exc:
        raise ToolError("缺少语料，请在仓库根目录运行 python scripts/build.py。") from exc
    encoder = retrieval.Encoder()
    vectors = retrieval.load_or_build_index(docs, digest, lambda: encoder)
    return docs, encoder, vectors, retrieval.Tfidf(docs)


def search_result(doc, score):
    meta = doc["meta"]
    source_path = "build/wiki/" + meta["path"]
    if doc["type"] == "resource":
        row = resources_by_id().get(doc["id"])
        if row is None or row["taxonomy"] != meta.get("taxonomy"):
            raise ToolError("资源清单与语料不一致，请重新运行 python scripts/build.py 并重启 MCP 服务。")
        if row["taxonomy"] == "risky":
            safe = risky_summary(row)
            return {"id": safe["id"], "type": "resource", "title": safe["name"], "text": safe["risk"],
                    "meta": {"taxonomy": "risky", "review": safe["review"], "path": meta["path"]},
                    "risk": safe["risk"], "as_of": safe["as_of"], "source_path": source_path, "score": score}
        as_of = row.get("as_of")
    else:
        as_of = meta.get("as_of")
    return {**doc, "score": score, "as_of": as_of, "source_path": source_path}


@server.tool()
@validate_call
def search_cs2_kb(query: Query, top_k: TopK = 3, category_filter: Query | None = None) -> dict[str, Any]:
    """用 BGE + TF-IDF 混合检索。可按片段 type、资源 taxonomy、category 或 scenario 筛选。"""
    docs, encoder, vectors, lexical = search_index()
    dense = retrieval.semantic_ranking(query, encoder, vectors)
    ranked = retrieval.hybrid_ranking(dense, lexical.rank(query))
    matches = []
    for index, score in ranked:
        doc = docs[index]
        categories = (doc["type"], *(doc["meta"].get(k, "") for k in ("taxonomy", "category", "scenario")))
        if category_filter and category_filter.casefold() not in (s.casefold() for s in categories):
            continue
        matches.append(search_result(doc, score))
        if len(matches) == top_k:
            break
    return {"backend": "hybrid", "results": matches}


if __name__ == "__main__":
    server.run(transport="stdio")
