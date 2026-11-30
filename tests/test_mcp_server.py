import asyncio
import json
import sys

import numpy as np
import pytest

pytest.importorskip("mcp")
from mcp import Client, StdioServerParameters
from mcp.server.mcpserver.exceptions import ToolError
from pydantic import ValidationError

from scripts import mcp_server as kb


@pytest.mark.parametrize(("query", "expected"), [
    ("  AK47  ", "wpn-ak47"), ("大狙", "wpn-awp"),
    ("Smoke Grenade", "util-smoke"), ("Defuse Kit", "gear-defuse-kit"),
])
def test_weapon_stats_and_provenance(query, expected):
    reply = kb.lookup_weapon(query)
    assert [row["id"] for row in reply["results"]] == [expected]
    assert reply["results"][0]["price"] > 0
    assert reply["as_of"] == kb.dataset("weapons.yaml")["as_of"]
    assert (kb.ROOT / reply["source_path"]).is_file() and reply["sources"]


def test_ambiguous_and_missing_names():
    assert {row["id"] for row in kb.lookup_weapon("M4")["results"]} == {"wpn-m4a4", "wpn-m4a1s"}
    assert kb.lookup_weapon("unlisted weapon")["results"] == []
    assert kb.lookup_map_callouts("unlisted map")["results"] == []
    assert kb.lookup_resource("unlisted site")["results"] == []


@pytest.mark.parametrize("name", ["de_mirage", "荒漠迷城", "MAP-MIRAGE"])
def test_map_callouts(name):
    reply = kb.lookup_map_callouts(name)
    rows = reply["results"][0]["callouts"]
    assert any("VIP" in row["zh"] and "Window" in row["en"] for row in rows)
    assert reply["source_path"] == "data/maps.yaml" and reply["as_of"] and reply["sources"]


def test_vrs_returns_only_the_requested_region_and_rows():
    reply = kb.get_vrs_ranking(" Asia ", 2)
    data = kb.dataset("vrs.json")
    assert reply["results"] == data["standings"]["asia"]["teams"][:2]
    assert reply["as_of"] == data["as_of"]
    assert reply["sources"] == [data["standings"]["asia"]["source_url"]]
    assert data["source_commit"] in reply["sources"][0]
    assert reply["source_path"] == "data/vrs.json"
    with pytest.raises(ToolError, match="global"):
        kb.get_vrs_ranking("unknown")


@pytest.mark.parametrize(("tool", "args"), [
    (kb.lookup_weapon, ["  "]), (kb.lookup_resource, [""]), (kb.lookup_map_callouts, ["\t"]),
    (kb.search_cs2_kb, [" "]), (kb.search_cs2_kb, ["q", 0]), (kb.search_cs2_kb, ["q", 21]),
    (kb.search_cs2_kb, ["q", 1, " "]), (kb.get_vrs_ranking, ["asia", 0]),
    (kb.get_vrs_ranking, ["asia", 31]), (kb.get_vrs_ranking, ["asia", True]),
])
def test_rejects_invalid_input_before_loading_model(tool, args):
    with pytest.raises(ValidationError):
        tool(*args)


def test_resource_alias_and_account_access_risk():
    entry, = kb.lookup_resource("demoparser")["results"]
    assert entry["id"] == "res-github-com-laihoe-demoparser" and entry["url"]
    entry, = kb.lookup_resource("88dog")["results"]
    assert "账号密码与令牌" in entry["risk"] and "未成年人不可参与" in entry["risk"]


def test_search_filters_all_ranked_rows_and_preserves_metadata(monkeypatch):
    docs = [{"id": "map-q", "type": "map", "title": "test", "text": "test",
             "meta": {"as_of": "2026-11-01", "path": "reference/maps.md#map-q"}},
            {"id": "wpn-q", "type": "weapon", "title": "second", "text": "another match",
             "meta": {"category": "rifle", "as_of": "2026-11-02", "sources": ["source"],
                      "path": "reference/weapons.md#wpn-q"}}]

    class LocalEncoder:
        def encode(self, text):
            assert text == kb.retrieval.QUERY_PREFIX + "test"
            return np.array([1.0, 0.0])

    monkeypatch.setattr(kb, "search_index", lambda: (
        docs, LocalEncoder(), np.eye(2), kb.retrieval.Tfidf(docs)))
    assert kb.search_cs2_kb("test", 1)["results"][0]["id"] == "map-q"
    reply = kb.search_cs2_kb("test", 1, "RIFLE")
    result, = reply["results"]
    assert reply["backend"] == "hybrid" and result["score"] == 1 / (kb.retrieval.FUSION["rank_constant"] + 2)
    assert result["meta"] == docs[1]["meta"] and result["as_of"] == docs[1]["meta"]["as_of"]
    assert result["source_path"] == "build/wiki/reference/weapons.md#wpn-q"
    assert kb.search_cs2_kb("test", 1, "no-such-type")["results"] == []


def test_both_resource_outputs_remove_addresses_in_names_aliases_and_free_text(monkeypatch):
    row = {"id": "res-example", "name": "Example.gg", "aliases": ["example-alias.test"],
           "url": "example.gg", "taxonomy": "risky", "review": "verified",
           "risk": "监管灰色地带、未成年人不可参与、不构成使用推荐。历史来源 https://other.test/path",
           "review_sources": ["https://other.test/path"], "as_of": "2026-11-30"}
    monkeypatch.setattr(kb, "resources_by_id", lambda: {row["id"]: row})
    chunk = {"id": row["id"], "type": "resource", "title": row["name"], "text": row["url"],
             "meta": {"taxonomy": "risky", "url": row["url"], "path": "resources/risky.md#res-example"}}
    structured, = kb.lookup_resource("example-alias.test")["results"]
    for reply in (structured, kb.search_result(chunk, 0.5)):
        wire = json.dumps(reply, ensure_ascii=False).lower()
        assert all(term not in wire for term in
                   ("example.gg", "example-alias.test", "other.test", "http", "review_sources", '"url"'))
        assert "未成年人不可参与" in wire and "不构成使用推荐" in wire


@pytest.mark.parametrize("resources", [{}, {"res-old": {"taxonomy": "risky"}}])
def test_stale_resource_chunk_requires_rebuild(monkeypatch, resources):
    monkeypatch.setattr(kb, "resources_by_id", lambda: resources)
    chunk = {"id": "res-old", "type": "resource", "text": "stale content",
             "meta": {"taxonomy": "market", "path": "resources/market.md#res-old"}}
    with pytest.raises(ToolError, match="build.py"):
        kb.search_result(chunk, 0.5)


def test_undated_glossary_preserves_source_without_fabricating_verification_date():
    chunk = {"id": "term-q", "type": "glossary", "title": "q", "text": "a term",
             "meta": {"path": "glossary.md#term-q"}}
    reply = kb.search_result(chunk, 0.5)
    assert reply["as_of"] is None and reply["source_path"] == "build/wiki/glossary.md#term-q"


def test_stdio_handshake_discovery_and_structured_result_outside_repo(tmp_path):
    async def check():
        params = StdioServerParameters(command=sys.executable, args=[str(kb.ROOT / "scripts/mcp_server.py")],
                                       cwd=tmp_path)
        async with Client(params) as client:
            tools = (await client.list_tools()).tools
            assert {t.name for t in tools} == {
                "lookup_weapon", "lookup_map_callouts", "lookup_resource", "get_vrs_ranking", "search_cs2_kb"}
            assert all(t.output_schema for t in tools)
            result = await client.call_tool("lookup_weapon", {"name": "AK47"})
            assert not result.is_error and result.structured_content["results"][0]["id"] == "wpn-ak47"
            assert (await client.call_tool("get_vrs_ranking", {"region": "unknown"})).is_error
            risky = await client.call_tool("lookup_resource", {"query": "Cases.gg"})
            assert "cases.gg" not in risky.model_dump_json().lower()

    asyncio.run(check())
