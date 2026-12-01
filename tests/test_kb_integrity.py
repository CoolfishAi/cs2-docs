"""Check source contracts and verify links against a fresh build in a temporary checkout."""
import json
import re
import shutil
import subprocess
import sys
import warnings
from collections import Counter
from datetime import date
from html.parser import HTMLParser
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit

import markdown
import pytest
import yaml
from mkdocs.config import load_config


ROOT = Path(__file__).resolve().parents[1]
SCHEMAS = {
    "lineups": {"lineups": "id map name side utility start aim throw effect mistake sources"},
    "commands": {"commands": "id name category purpose example scope sources"},
    "facts": {"facts": "id topic statement sources as_of refresh"},
    "maps": {"maps": "id name zh_name pool rotation_note summary callouts"},
    "resources": {"resources": "id name url taxonomy sources as_of review category_src risk tagline "
                               "key_params use features language link_status audience"},
    "updates": {"milestones": "id date title category summary impact sources confidence"},
    "teams": {"teams": "id name aliases region country points roster profile major_history sources"},
    "weapons": {
        "weapons": "id name zh_name category side price kill_reward damage armor_pen mag notes",
        "grenades": "id name zh_name side price duration effect",
        "gear": "id name zh_name side price effect",
    },
    "glossary": {"terms": "term en zh def scenario"},
    "questions": {"questions": "q must truth"},
}
OPENING_WARNINGS = ("监管灰色地带", "未成年人不可参与", "非 Valve 官方玩法", "饰品价值与退款无官方保障", "不构成使用推荐")
PROMOTION = re.compile(r"推荐|划算|首选|靠谱|稳赚|强推|必玩|首推|(?:立即|赶快|点击|(?<!不)建议)(?:注册|参与|充值|使用|体验)|(?:输入|使用)(?:优惠码|推广码|邀请码)")
# Negative disclosures must remain visible even though they contain the word 推荐.
DISCLAIMER = re.compile(r"不(?:构成(?:使用)?|作(?:使用)?|予|建议)?推荐")


def check_mapping_tokens(node, where):
    # A stray comma in an inline mapping silently creates another key with an
    # implicit null value. An unquoted colon can create a mapping inside a list.
    if isinstance(node, yaml.MappingNode):
        keys = []
        for key, value in node.value:
            assert isinstance(key, yaml.ScalarNode), where
            keys.append(key.value)
            assert not (value.tag == "tag:yaml.org,2002:null" and value.value == ""), (
                f"{where}:{key.start_mark.line + 1}: missing value for {key.value!r}; "
                "quote text containing a comma in a flow mapping or write null explicitly"
            )
            check_mapping_tokens(value, where)
        unique(keys, where)
    elif isinstance(node, yaml.SequenceNode):
        for child in node.value:
            check_mapping_tokens(child, where)


def parse_yaml(text, where):
    value = yaml.safe_load(text)
    assert isinstance(value, dict) and value, where
    check_mapping_tokens(yaml.compose(text, Loader=yaml.SafeLoader), where)
    return value


def read_yaml(path):
    return parse_yaml(path.read_text(encoding="utf-8-sig"), path)


def required(row, fields, where):
    assert isinstance(row, dict), where
    for key in fields.split():
        assert key in row and row[key] is not None, f"{where}: missing {key}"
        value = row[key]
        if isinstance(value, str):
            assert value.strip(), f"{where}: blank {key}"
        if isinstance(value, (list, dict)):
            assert value, f"{where}: empty {key}"


def strings(value, where, *, allow_empty=False):
    assert isinstance(value, list) and (allow_empty or value), where
    assert all(isinstance(word, str) and word.strip() for word in value), where


def iso_date(value, where):
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(value)), where
    return date.fromisoformat(str(value))


def unique(values, where):
    duplicates = [key for key, count in Counter(values).items() if count > 1]
    assert not duplicates, f"{where}: duplicate IDs {duplicates}"


def test_flow_mapping_cannot_silently_truncate_a_definition():
    broken = "terms: [{term: Demo, def: First half, second half}]"
    assert yaml.safe_load(broken)["terms"][0]["def"] == "First half"
    with pytest.raises(AssertionError, match="missing value for 'second half'"):
        parse_yaml(broken, "glossary.yaml")
    assert parse_yaml('terms: [{term: Demo, def: "First half, second half"}]', "glossary.yaml")


@pytest.mark.parametrize(("copy", "promoted"), [
    ("仅作记录，不构成使用推荐；不建议参与", False),
    ("生态记录，不作推荐", False),
    ("建议参与", True),
    ("不构成使用推荐，但这个站点划算、靠谱", True),
    ("首选平台，点击注册", True),
])
def test_risky_wording_distinguishes_cautions_from_promotions(copy, promoted):
    assert bool(PROMOTION.search(DISCLAIMER.sub("", copy))) is promoted


@pytest.fixture(scope="module")
def resources():
    return read_yaml(ROOT / "data/resources.yaml")["resources"]


def test_resource_outputs_reproduce_from_source_documents_and_overrides(tmp_path):
    (tmp_path / "scripts").mkdir()
    (tmp_path / "data").mkdir()
    shutil.copytree(ROOT / "docs/glm", tmp_path / "docs/glm")
    shutil.copyfile(ROOT / "scripts/merge_resources.py", tmp_path / "scripts/merge_resources.py")
    shutil.copyfile(ROOT / "data/overrides.yaml", tmp_path / "data/overrides.yaml")
    result = subprocess.run([sys.executable, "scripts/merge_resources.py"], cwd=tmp_path,
                            capture_output=True, text=True, encoding="utf-8")
    assert result.returncode == 0, result.stderr
    assert not re.search(r"^WARN\b", result.stdout, re.M), result.stdout
    for name in ("resources.yaml", "resources.csv", "conflicts.md"):
        expected = (tmp_path / "data" / name).read_text(encoding="utf-8")
        committed = (ROOT / "data" / name).read_text(encoding="utf-8")
        assert committed == expected, f"data/{name} differs from scripts/merge_resources.py output"


def test_structured_sources_have_required_records_and_fields():
    inputs = [*sorted((ROOT / "data").rglob("*.yaml")), ROOT / "content/glossary.yaml"]
    assert {p.stem for p in inputs} == set(SCHEMAS) | {"overrides"}, "Add a schema for each source dataset"
    for path in inputs:
        doc = read_yaml(path)
        if path.stem == "overrides":
            assert isinstance(doc["patch"], dict)
            assert all(isinstance(k, str) and isinstance(v, dict) and v for k, v in doc["patch"].items())
            strings(doc["remove"], path, allow_empty=True)
            assert isinstance(doc["add"], list), path
            for row in doc["add"]:
                required(row, SCHEMAS["resources"]["resources"], path)
            continue
        if path.stem in ("maps", "weapons", "updates", "lineups", "commands", "teams"):
            required(doc, "as_of note", path)
            iso_date(doc["as_of"], path)
        if path.stem in ("maps", "weapons"):
            strings(doc.get("sources") or doc.get("review_sources"), path)
        if path.stem == "maps":
            required(doc, "active_duty_season", path)
        if path.stem == "lineups":
            required(doc, "jumpthrow", path)
        if path.stem == "resources":
            assert isinstance(doc["taxonomy"], dict) and doc["taxonomy"], path
        for collection, fields in SCHEMAS[path.stem].items():
            rows = doc[collection]
            assert isinstance(rows, list) and rows, f"{path}:{collection}"
            id_field = {"questions": "q", "terms": "term"}.get(collection, "id")
            for i, row in enumerate(rows, 1):
                where = f"{path.name}:{collection}[{i}]"
                required(row, fields, where)
                for key in fields.split():
                    if key not in {"sources", "category_src", "must", "callouts", "aliases", "roster"}:
                        assert not isinstance(row[key], (list, dict)), f"{where}.{key}: expected scalar"
                for key in ("sources", "review_sources", "category_src", "must"):
                    if key in row:
                        strings(row[key], f"{where}.{key}")
                if collection == "resources":
                    assert row["taxonomy"] in doc["taxonomy"], where
                    assert row["review"] in {"verified", "ok", "needs_review", "conflict"}, where
                    for key in ("aliases", "tags"):
                        strings(row.get(key), f"{where}.{key}", allow_empty=True)
                if collection == "facts":
                    iso_date(row["as_of"], where)
                if collection == "questions":
                    kind = row.get("kind", "single")
                    assert kind in {"single", "multi", "boundary"}, where
                    if kind == "boundary":
                        strings(row.get("evidence_pages"), where)
                    else:
                        assert "evidence_pages" not in row, where
                if collection == "maps":
                    assert isinstance(row["callouts"], list), where
                    for callout in row["callouts"]:
                        required(callout, "zh en desc", where)
                if collection == "teams":
                    assert "vrs_global_rank" in row and "vrs_asia_rank" in row, where
                    strings(row["aliases"], f"{where}.aliases")
                    strings(row["roster"], f"{where}.roster")
                    assert row["vrs_global_rank"] is None or isinstance(row["vrs_global_rank"], int), where
                    assert row["vrs_asia_rank"] is None or isinstance(row["vrs_asia_rank"], int), where
                    assert isinstance(row["points"], int) and row["points"] > 0, where
                if collection == "weapons":
                    assert "rpm" in row, where  # null is valid for a manually cycled weapon.
            unique((r[id_field] for r in rows), f"{path}:{collection}")


def test_article_metadata_and_resource_references(resources):
    ids = []
    known = {r["id"] for r in resources}
    for path in sorted((ROOT / "content").rglob("*.md")):
        match = re.match(r"\A---\n(.+?)\n---\n(.+)\Z", path.read_text(encoding="utf-8-sig"), re.S)
        assert match, f"{path}: incomplete frontmatter or missing content"
        fm = parse_yaml(match[1], path)
        required(fm, "id title scenario tags as_of confidence volatility sources", path)
        ids.append(fm["id"])
        assert fm["scenario"] == path.relative_to(ROOT / "content").parts[0], path
        assert fm["confidence"] in {"official", "high", "medium", "low"}, path
        assert fm["volatility"] in {"high", "medium", "low"}, path
        strings(fm["tags"], path)
        strings(fm["sources"], path)
        strings(fm.get("related_resources"), path, allow_empty=True)
        references = set(fm["related_resources"]) | {s for s in fm["sources"] if s.startswith("res-")}
        assert references <= known, f"{path}: unknown resources {references - known}"
        as_of = iso_date(fm["as_of"], path)
        if fm["volatility"] == "high" and (date.today() - as_of).days > 90:
            warnings.warn(f"{path.name}: high-volatility article last reviewed {as_of}", stacklevel=1)
    assert ids, "No Markdown articles found"
    unique(ids, "article frontmatter")


def test_risky_resources_have_neutral_copy_and_warnings(resources):
    for row in resources:
        categories = " ".join(row["category_src"])
        if any(group in categories for group in ("开箱类", "充值类")):
            assert row["taxonomy"] == "risky", row["id"]
        if row["taxonomy"] != "risky":
            continue
        copy = "\n".join(str(value) for key, value in row.items() if isinstance(value, str))
        promotion = PROMOTION.search(DISCLAIMER.sub("", copy))
        assert not promotion, f"{row['id']}: promotional wording {promotion[0]}"
        risk = row["risk"]
        assert "风险" in risk or "无官方保障" in risk, row["id"]
        if "开箱类" in categories:
            for notice in OPENING_WARNINGS:
                assert notice in risk, f"{row['id']}: missing {notice}"
            profile = " ".join(row.get(k, "") for k in ("name", "tagline", "use", "features"))
            if re.search(r"上号|自开号|代购|代开", profile):
                for notice in ("账号密码", "令牌", "账号风险极高"):
                    assert notice in risk, f"{row['id']}: missing {notice}"
        if "充值类" in categories:
            assert "资金" in risk and "合规风险" in risk, row["id"]
        if "商人工具" in categories:
            assert "用户协议" in risk and "账号风险" in risk, row["id"]


class Page(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.html = html
        self.ids = Counter()
        self.hrefs = []
        self.rows = {}
        self.row_text = None
        self.feed(html)
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "tr":
            self.row_text = []
        if attrs.get("id"):
            self.ids[attrs["id"]] += 1
            if self.row_text is not None:
                self.rows[attrs["id"]] = self.row_text
        if tag == "a" and attrs.get("href"):
            self.hrefs.append(attrs["href"])

    def handle_data(self, data):
        if self.row_text is not None:
            self.row_text.append(data)

    def handle_endtag(self, tag):
        if tag == "tr":
            self.row_text = None


@pytest.fixture(scope="module")
def fresh_build(tmp_path_factory):
    project = tmp_path_factory.mktemp("kb-integrity")
    for directory in ("content", "data", "scripts", "wiki"):
        shutil.copytree(ROOT / directory, project / directory, ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copyfile(ROOT / "mkdocs.yml", project / "mkdocs.yml")
    subprocess.run([sys.executable, "scripts/build.py"], cwd=project, check=True)
    build = project / "build"
    assert "⚠" not in (build / "build_report.md").read_text(encoding="utf-8")
    corpus = [json.loads(line) for line in (build / "corpus.jsonl").read_text(encoding="utf-8").splitlines()]
    assert corpus, "empty generated corpus"
    # Use MkDocs' configured Markdown renderer, including implicit heading IDs.
    # Plugins and post-build hooks run separately in the strict site build.
    config = load_config(config_file=str(project / "mkdocs.yml"), plugins=[], hooks=[])
    wiki = build / "wiki"
    pages = {}
    for path in wiki.rglob("*.md"):
        html = markdown.markdown(path.read_text(encoding="utf-8"), extensions=config.markdown_extensions,
                                 extension_configs=config.mdx_configs)
        pages[path.relative_to(wiki).as_posix()] = Page(html)
    return corpus, pages


def test_fresh_corpus_links_resolve_to_pages_and_rendered_anchors(fresh_build):
    corpus, pages = fresh_build
    unique((row["id"] for row in corpus), "corpus")
    for row in corpus:
        required(row, "id type title text meta", "corpus")
        path = row["meta"]["path"]
        url = urlsplit(path)
        assert not (url.scheme or url.netloc or url.query or "\\" in path), (row["id"], path)
        page = unquote(url.path)
        assert ".." not in PurePosixPath(page).parts and page in pages, (row["id"], path)
        if url.fragment:
            assert pages[page].ids[unquote(url.fragment)] == 1, (row["id"], path)
        else:
            assert row["type"] == "article" and row["id"].endswith("#0"), (row["id"], path)


def test_article_review_badges_and_weapon_controls_stay_out_of_corpus(fresh_build):
    from html import escape

    corpus, pages = fresh_build
    levels = {"official": "官方", "high": "高", "medium": "中", "low": "低"}
    for path in (ROOT / "content").glob("*/*.md"):
        fm = yaml.safe_load(path.read_text(encoding="utf-8-sig").split("---", 2)[1])
        html = pages[path.relative_to(ROOT / "content").as_posix()].html
        assert re.search(r'</h1>\s*<dl class="article-metadata"', html), path
        assert f'<time datetime="{fm["as_of"]}">{fm["as_of"]}</time>' in html, path
        assert f'<dt>置信度</dt><dd>{levels[fm["confidence"]]}</dd>' in html, path
        assert f'<dt>易变性</dt><dd>{levels[fm["volatility"]]}</dd>' in html, path
        if fm.get("disclaimer"):
            assert re.search(r'</dl>\s*<aside class="article-disclaimer"', html), path
            assert escape(fm["disclaimer"]) in html, path
        else:
            assert "article-disclaimer" not in html, path
    for row in corpus:
        for marker in ("article-metadata", "article-disclaimer", "data-compare-", "weapon-comparison"):
            assert marker not in row["text"], row["id"]


def test_mermaid_fences_use_a_runtime_specific_class(fresh_build):
    """Keep SuperFences output separate from Material's Mermaid integration.

    SuperFences nests the source in ``<code>``.  The custom browser loader
    extracts that text before rendering, while Material's bundled loader must
    not scan the same node a second time.
    """
    _, pages = fresh_build
    mermaid_pages = [page for page in pages.values() if 'class="mermaid-diagram"' in page.html]
    assert len(mermaid_pages) == len(list((ROOT / "content").rglob("*.md")))

    loader = (ROOT / "wiki/mermaid.js").read_text(encoding="utf-8")
    assert 'querySelectorAll("pre.mermaid-diagram")' in loader
    assert 'block.querySelector("code")' in loader
    assert 'querySelectorAll("pre.mermaid")' not in loader


def test_wiki_home_and_semantic_console_expose_primary_entry_points():
    home = (ROOT / "wiki/index.md").read_text(encoding="utf-8")
    semantic = (ROOT / "wiki/semantic.md").read_text(encoding="utf-8")
    css = (ROOT / "wiki/reading.css").read_text(encoding="utf-8")
    assert 'class="wiki-hero"' in home
    assert 'trading/04-patterns-and-collections.md' in home
    assert 'reference/collections.md' in home
    assert 'class="semantic-hero"' in semantic
    assert 'data-query="爪子刀 P4 和蓝宝石怎么区分？"' in semantic
    assert 'data-query' in (ROOT / "wiki/search.js").read_text(encoding="utf-8")
    assert ".wiki-card-grid" in css and ".semantic-result-meta" in css


def test_major_cross_event_comparison_is_self_contained(fresh_build):
    corpus, _ = fresh_build
    matches = [row for row in corpus if row["type"] == "article" and all(term in row["text"] for term in ("NAVI", "Spirit", "Vitality"))]
    assert matches, "Major cross-event comparison must be answerable from one article chunk"


def test_weapon_comparison_reads_the_complete_static_game_table(fresh_build):
    _, pages = fresh_build
    page = pages["reference/weapons.md"]
    source = read_yaml(ROOT / "data/weapons.yaml")
    assert page.ids["weapon-comparison"] == 1
    assert page.html.count("data-compare-weapon") == len(source["weapons"])
    for weapon in source["weapons"]:
        cells = [cell.strip() for cell in page.rows[weapon["id"]] if cell.strip()]
        assert cells[4:10] == [
            f'${weapon["price"]:,}', f'${weapon["kill_reward"]}', str(weapon["damage"]),
            weapon["armor_pen"], f'{weapon["rpm"]} RPM' if weapon["rpm"] else "—", f'{weapon["mag"]} 发',
        ], weapon["id"]


def site_target(url):
    parts = urlsplit(url if "://" in url or url.startswith("//") else "//" + url)
    return (parts.hostname or "").lower().removeprefix("www."), unquote(parts.path).lower().rstrip("/")


def test_patch_notes_snapshot_reaches_wiki_and_corpus(fresh_build):
    corpus, pages = fresh_build
    snapshot = json.loads((ROOT / "data/patch_notes.json").read_text(encoding="utf-8"))
    chunks = {r["id"]: r for r in corpus if r["type"] == "patch"}
    notes = snapshot["notes"]
    assert snapshot["appid"] == 730 and notes
    assert snapshot["as_of"] == max(n["date"] for n in notes)
    assert set(chunks) == {"patch-" + n["gid"] for n in notes}
    page = pages["reference/patch-notes.md"]
    for note in notes:
        chunk = chunks["patch-" + note["gid"]]
        assert chunk["meta"]["as_of"] == note["date"]
        assert chunk["meta"]["sources"] == [note["url"]]
        assert chunk["meta"]["review_pages"] == sorted(chunk["meta"]["review_pages"])
        assert note["url"] in page.hrefs and note["content_excerpt"] in chunk["text"]


@pytest.mark.parametrize(("dataset", "chunk_type"), [("lineups", "lineup"), ("commands", "command")])
def test_practice_references_publish_every_record_with_evidence(fresh_build, dataset, chunk_type):
    corpus, pages = fresh_build
    source = read_yaml(ROOT / f"data/{dataset}.yaml")
    chunks = {r["id"]: r for r in corpus if r["type"] == chunk_type}
    assert set(chunks) == {r["id"] for r in source[dataset]}
    page = pages[f"reference/{dataset}.md"]
    maps = {r["name"] for r in read_yaml(ROOT / "data/maps.yaml")["maps"]}
    for record in source[dataset]:
        doc = chunks[record["id"]]
        assert doc["meta"]["sources"] == record["sources"]
        assert doc["meta"]["as_of"] == str(source["as_of"])
        for url in record["sources"]:
            assert urlsplit(url).scheme == "https" and urlsplit(url).hostname
            assert url in page.hrefs
        if chunk_type == "lineup":
            assert record["map"] in maps and record["side"] in {"CT", "T"}
            assert all(record[k] in doc["text"] for k in ("start", "aim", "throw", "effect", "mistake"))
        else:
            assert record["example"] in doc["text"] and record["scope"] in doc["text"]


def test_published_risky_entries_keep_warnings_without_outbound_links(fresh_build, resources):
    corpus, pages = fresh_build
    risky = [r for r in resources if r["taxonomy"] == "risky"]
    targets = {site_target(r["url"]) for r in risky}
    documents = {r["id"]: r for r in corpus}
    for row in risky:
        chunk = documents[row["id"]]
        link = urlsplit(chunk["meta"]["path"])
        published_row = "".join(pages[link.path].rows[unquote(link.fragment)])
        for copy in (chunk["text"], published_row):
            assert row["risk"] in copy, row["id"]
            assert not PROMOTION.search(DISCLAIMER.sub("", copy)), row["id"]
        assert not chunk["meta"].get("url"), row["id"]
    outbound = [(path, href) for path, page in pages.items() for href in page.hrefs
                if urlsplit(href).netloc]
    for chunk in corpus:
        serialized = json.dumps([chunk["meta"], chunk["text"]], ensure_ascii=False)
        outbound.extend((chunk["id"], href) for href in re.findall(r'https?://[^\s"<>，。、；）)]+', serialized))
    for origin, url in outbound:
        host, route = site_target(url)
        for banned_host, banned_route in targets:
            if host == banned_host or host.endswith("." + banned_host):
                assert banned_route and not (route == banned_route or route.startswith(banned_route + "/")), (origin, url)
