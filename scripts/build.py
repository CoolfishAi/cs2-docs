"""Build Wiki pages + RAG corpus from content/ and data/.
Usage: python scripts/build.py
Outputs: build/wiki/**.md, build/corpus.jsonl, build/build_report.md
"""
import os, re, sys, json, glob, shutil, yaml
from pathlib import Path
from html import escape
from itertools import count
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "build")
wiki = Path(OUT, "wiki")
if wiki.resolve() != Path(ROOT, "build", "wiki"):
    raise RuntimeError("Unexpected wiki output path")
if wiki.exists():
    shutil.rmtree(wiki)
wiki.mkdir(parents=True)
for page in ("index.md", "semantic.md"):
    shutil.copyfile(Path(ROOT, "wiki", page), wiki / page)

data = yaml.safe_load(open(os.path.join(ROOT, "data", "resources.yaml"), encoding="utf-8"))
RES = {r["id"]: r for r in data["resources"]}
TAX = data["taxonomy"]
facts = yaml.safe_load(open(os.path.join(ROOT, "data", "facts.yaml"), encoding="utf-8"))["facts"]
gloss = yaml.safe_load(open(os.path.join(ROOT, "content", "glossary.yaml"), encoding="utf-8"))["terms"]
report, corpus = [], []

def anchor_id(cid):
    return re.sub(r"[^\w-]+", "-", cid).strip("-")


REF_PAGES = {"fact": "reference/facts.md", "glossary": "glossary.md",
             "map": "reference/maps.md", "weapon": "reference/weapons.md", "update": "reference/updates.md",
             "lineup": "reference/lineups.md", "command": "reference/commands.md",
             "patch": "reference/patch-notes.md", "collection": "reference/collections.md",
             "team": "reference/teams.md"}


def add(cid, ctype, title, text, meta):
    if ctype in REF_PAGES:
        meta["path"] = f"{REF_PAGES[ctype]}#{anchor_id(cid)}"
    corpus.append({"id": cid, "type": ctype, "title": title, "text": text.strip(), "meta": meta})

# ---- articles ----
def article_metadata(fm):
    levels = {"official": "官方", "high": "高", "medium": "中", "low": "低"}
    date = escape(str(fm["as_of"]))
    details = [("核验日期", f'<time datetime="{date}">{date}</time>'),
               ("置信度", escape(levels[fm["confidence"]])),
               ("易变性", escape(levels[fm["volatility"]]))]
    badges = "".join(f"<div><dt>{label}</dt><dd>{value}</dd></div>" for label, value in details)
    html = f'<dl class="article-metadata" aria-label="文章核验信息">{badges}</dl>'
    if fm.get("disclaimer"):
        html += (f'\n<aside class="article-disclaimer" aria-label="风险提示">'
                 f'<strong>风险提示</strong> {escape(fm["disclaimer"])}</aside>')
    return html


for p in sorted(glob.glob(os.path.join(ROOT, "content", "*", "*.md"))):
    raw = open(p, encoding="utf-8-sig").read().replace("\r\n", "\n")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", raw, re.S)
    fm, body = yaml.safe_load(m.group(1)), m.group(2)
    rel = os.path.relpath(p, os.path.join(ROOT, "content"))
    for rid in fm.get("related_resources", []):
        if rid not in RES:
            report.append(f"- ⚠️ `{rel}` 引用了不存在的资源 id: `{rid}`")
    # wiki page: body + related resources
    rel_md = ""
    if fm.get("related_resources"):
        rel_md = "\n\n## 相关资源\n" + "\n".join(
            (f"- {RES[r]['name']} — {RES[r].get('risk', '')}" if RES[r]["taxonomy"] == "risky" else
             f"- [{RES[r]['name']}](https://{re.sub('^https?://','',RES[r]['url']).split('（')[0]}) — {RES[r].get('tagline','')}")
            for r in fm["related_resources"] if r in RES)
    dest = os.path.join(OUT, "wiki", rel)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    section_numbers = count(1)
    linked_body = re.sub(r"^## .+$", lambda m: f"{m[0]} {{ #section-{next(section_numbers)} }}", body, flags=re.M)
    linked_body = re.sub(r"^# .+$", lambda m: m[0] + "\n\n" + article_metadata(fm),
                         linked_body, count=1, flags=re.M)
    open(dest, "w", encoding="utf-8").write(linked_body.strip() + rel_md + "\n")
    # chunks by H2, with title prefix so each chunk is self-contained
    parts = re.split(r"\n(?=## )", body)
    h1 = re.search(r"^# (.+)$", body, re.M).group(1)
    for i, part in enumerate(parts):
        if part.lstrip().startswith("# ") and "## " not in part.split("\n", 1)[0] and i == 0:
            part = re.sub(r"^# .+\n", "", part.strip())
            sec = "概述"
        else:
            sec = re.match(r"## (.+)", part.strip()).group(1) if part.strip().startswith("##") else "概述"
        text = f"【{h1} / {sec}】\n{part.strip()}"
        if len(part.strip()) < 30: continue
        add(f"{fm['id']}#{i}", "article", h1, text,
            {"scenario": fm["scenario"], "as_of": str(fm["as_of"]), "confidence": fm["confidence"],
             "volatility": fm["volatility"], "tags": fm.get("tags", []), "path": Path(rel).as_posix() + (f"#section-{i}" if i else "")})

# ---- glossary ----
terms_md = ["# CS2 中英术语表\n"]
for t in gloss:
    terms_md.extend([f"## {t['term']} · {t['zh']} {{ #{anchor_id('term-' + t['term'])} }}\n", f"{t['en']}。{t['def']}\n"])
    add(f"term-{t['term']}", "glossary", t["term"],
        f"术语「{t['term']}」（{t['en']}，{t['zh']}）：{t['def']}", {"scenario": t["scenario"]})

(wiki / "glossary.md").write_text("\n".join(terms_md), encoding="utf-8")

# ---- facts ----
(wiki / "reference").mkdir(exist_ok=True)
fact_lines = ["# 时效性事实与来源\n"]
for f in facts:
    fact_lines.extend([f"## {f['topic']} {{ #{anchor_id(f['id'])} }}\n", f"{f['statement']}\n",
                       f"核验于 {f['as_of']} · 资料来源：{'、'.join(f['sources'])}\n"])
    add(f["id"], "fact", f["topic"], f"【{f['topic']}｜核验于 {f['as_of']}】{f['statement']}",
        {"as_of": str(f["as_of"]), "refresh": f.get("refresh", ""), "sources": f.get("sources", [])})

(wiki / "reference/facts.md").write_text("\n".join(fact_lines), encoding="utf-8")

# ---- resources ----
resdir = os.path.join(OUT, "wiki", "resources")
os.makedirs(resdir, exist_ok=True)
bytax = {}
for r in data["resources"]:
    bytax.setdefault(r["taxonomy"], []).append(r)
    risky = r["taxonomy"] == "risky"
    address = "" if risky else f"资料地址：{r['url']}。"
    parts = [f"「{r['name']}」是{r.get('tagline') or r.get('use','')}。{address}分类：{TAX.get(r['taxonomy'], r['taxonomy'])}。"]
    if r.get("use"): parts.append(f"主要用途：{r['use']}。")
    if r.get("key_params"): parts.append(f"关键参数：{r['key_params']}。")
    if r.get("features"): parts.append(f"特色：{r['features']}。")
    if r.get("risk"): parts.append(f"风险提示：{r['risk']}。")
    if r.get("as_of"): parts.append(f"时效：{r['as_of']}。")
    if r.get("verified_note"): parts.append(f"复核记录：{r['verified_note']}")
    if r.get("review") in ("needs_review", "conflict"): parts.append("（该条目数据待复核。）")
    meta = {"taxonomy": r["taxonomy"], "review": r.get("review"),
            "path": f"resources/{r['taxonomy']}.md#{anchor_id(r['id'])}"}
    if not risky:
        meta.update(url=r["url"], review_sources=r.get("review_sources", []))
    add(r["id"], "resource", r["name"], "".join(parts), meta)
for tx, lst in bytax.items():
    headers = ["名称", "定位", "关键参数", "风险", "状态"]
    if tx != "risky":
        headers.insert(1, "网址")
    lines = [f"# {TAX.get(tx, tx)}\n", "| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    for r in lst:
        c = lambda s: (s or "").replace("|", "\\|").replace("\n", " ")
        cells = [f"<span id='{anchor_id(r['id'])}'>{c(r['name'])}</span>", c(r.get('tagline')),
                 c(r.get('key_params')), c(r.get('risk')), r.get('review')]
        if tx != "risky":
            cells.insert(1, c(r["url"]))
        lines.append("| " + " | ".join(cells) + " |")
    reviewed = [r for r in lst if r.get("review_sources")]
    if reviewed:
        lines.append("\n## 复核记录\n")
        for r in reviewed:
            sources = "" if tx == "risky" else " · ".join(f"[来源 {i}]({url})" for i, url in enumerate(r["review_sources"], 1))
            lines.append(f"- **{r['name']}**（{r.get('as_of', '')}）：{r.get('verified_note', '')} {sources}".rstrip())
    open(os.path.join(resdir, f"{tx}.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")

# ---- reference data: weapons / maps / updates ----
refdir = os.path.join(OUT, "wiki", "reference")
os.makedirs(refdir, exist_ok=True)
esc = lambda s: ("" if s is None else str(s)).replace("|", "\\|").replace("\n", " ")

def source_links(sources):
    return " · ".join(f"[资料 {i}]({url})" for i, url in enumerate(sources, 1))


# 1. weapons
wpn_path = os.path.join(ROOT, "data", "weapons.yaml")
if os.path.exists(wpn_path):
    wpn_data = yaml.safe_load(open(wpn_path, encoding="utf-8"))
    w_as_of = wpn_data.get("as_of", "")
    CAT_CN = {"rifle": "步枪", "sniper": "狙击枪", "pistol": "手枪", "smg": "冲锋枪", "shotgun": "霰弹枪", "mg": "机枪"}
    w_lines = [f"# CS2 武器、投掷物与装备数据表\n", f"> {wpn_data.get('note', '')}（核验日期：{w_as_of}）\n",
               "## 武器\n", '<div id="weapon-comparison"></div>\n',
               "| 武器 | 中文名 | 类别 | 阵营 | <span data-compare-stat>价格</span> | 击杀奖励 | "
               "<span data-compare-stat>基础伤害</span> | <span data-compare-stat>穿甲率</span> | "
               "<span data-compare-stat>射速(RPM)</span> | <span data-compare-stat>弹匣</span> | 特点 |",
               "|---|---|---|---|---|---|---|---|---|---|---|"]
    w_lines.insert(2, source_links(wpn_data["sources"]) + "\n")
    for w in wpn_data.get("weapons", []):
        cat_zh = CAT_CN.get(w["category"], w["category"])
        rpm_txt = f"{w['rpm']} RPM" if w.get("rpm") else "—"
        w_lines.append(f"| <span id='{anchor_id(w['id'])}' data-compare-weapon>{esc(escape(w['name']))}</span> | {esc(w['zh_name'])} | {cat_zh} | {esc(w['side'])} | ${w['price']:,} | ${w['kill_reward']} | {esc(w['damage'])} | {esc(w['armor_pen'])} | {rpm_txt} | {w['mag']} 发 | {esc(w['notes'])} |")
        rpm_part = f"射速 {w['rpm']} RPM，" if w.get("rpm") else ""
        text = (f"【武器数据 / {w['name']}（{w['zh_name']}）】{w['name']}（{w['zh_name']}，{w['side']} 方{cat_zh}）："
                f"价格 ${w['price']:,}，击杀奖励 ${w['kill_reward']}，基础身体伤害 {w['damage']}，穿甲率 {w['armor_pen']}，"
                f"{rpm_part}弹匣容量 {w['mag']} 发。特点：{w['notes']}（核验于 {w_as_of}）")
        add(w["id"], "weapon", f"{w['name']}（{w['zh_name']}）", text,
            {"category": w["category"], "side": w["side"], "price": w["price"], "as_of": str(w_as_of), "sources": wpn_data["sources"]})

    w_lines.extend(["\n## 投掷物\n", "| 道具 | 中文名 | 阵营 | 价格 | 持续时间 | 效果与机制 |", "|---|---|---|---|---|---|"])
    for g in wpn_data.get("grenades", []):
        w_lines.append(f"| <span id='{anchor_id(g['id'])}'>{esc(g['name'])}</span> | {esc(g['zh_name'])} | {esc(g['side'])} | ${g['price']} | {esc(g['duration'])} | {esc(g['effect'])} |")
        text = (f"【投掷物数据 / {g['name']}（{g['zh_name']}）】{g['name']}（{g['zh_name']}，{g['side']} 方）："
                f"价格 ${g['price']}，持续 {g['duration']}。效果：{g['effect']}（核验于 {w_as_of}）")
        add(g["id"], "weapon", f"{g['name']}（{g['zh_name']}）", text,
            {"category": "grenade", "side": g["side"], "price": g["price"], "as_of": str(w_as_of), "sources": wpn_data["sources"]})

    w_lines.extend(["\n## 护甲与装备\n", "| 装备 | 中文名 | 阵营 | 价格 | 作用与机制 |", "|---|---|---|---|---|"])
    for gr in wpn_data.get("gear", []):
        w_lines.append(f"| <span id='{anchor_id(gr['id'])}'>{esc(gr['name'])}</span> | {esc(gr['zh_name'])} | {esc(gr['side'])} | ${gr['price']} | {esc(gr['effect'])} |")
        text = (f"【装备数据 / {gr['name']}（{gr['zh_name']}）】{gr['name']}（{gr['zh_name']}，{gr['side']} 方）："
                f"价格 ${gr['price']}。作用：{gr['effect']}（核验于 {w_as_of}）")
        add(gr["id"], "weapon", f"{gr['name']}（{gr['zh_name']}）", text,
            {"category": "gear", "side": gr["side"], "price": gr["price"], "as_of": str(w_as_of), "sources": wpn_data["sources"]})
    open(os.path.join(refdir, "weapons.md"), "w", encoding="utf-8").write("\n".join(w_lines) + "\n")

# 2. maps
map_path = os.path.join(ROOT, "data", "maps.yaml")
if os.path.exists(map_path):
    map_data = yaml.safe_load(open(map_path, encoding="utf-8"))
    m_as_of = map_data.get("as_of", "")
    m_lines = [f"# CS2 现役竞技地图与核心点位\n",
               f"> 当前口径：{map_data.get('active_duty_season', '')} · {map_data.get('note', '')}（核验日期：{m_as_of}）\n"]
    m_lines.append(source_links(map_data["sources"]) + "\n")
    for mp in map_data.get("maps", []):
        m_lines.append(f"## {mp['name']}（{mp['zh_name']}） {{ #{anchor_id(mp['id'])} }}\n")
        m_lines.append(f"- 图池状态：{mp['pool']}（{mp['rotation_note']}）\n- 地图简介：{mp['summary']}\n")
        m_lines.append("| 中文报点 | 英文 | 俗称/别名 | 说明 |\n|---|---|---|---|")
        c_parts = []
        for c in mp.get("callouts", []):
            m_lines.append(f"| {esc(c['zh'])} | {esc(c['en'])} | {esc(c.get('alias', ''))} | {esc(c['desc'])} |")
            alias_txt = f"（又名{c['alias']}）" if c.get("alias") and c["alias"] != c["zh"] else ""
            c_parts.append(f"{c['zh']}{alias_txt}（{c['en']}）：{c['desc']}")
        m_lines.append("")
        text = (f"【地图点位 / {mp['name']}（{mp['zh_name']}）】图池：{mp['pool']}（{mp['rotation_note']}）。"
                f"简介：{mp['summary']} 核心报点：{' '.join(c_parts)}（核验于 {m_as_of}）")
        add(mp["id"], "map", f"{mp['name']}（{mp['zh_name']}）", text,
            {"pool": mp["pool"], "as_of": str(m_as_of), "sources": map_data["sources"]})
    open(os.path.join(refdir, "maps.md"), "w", encoding="utf-8").write("\n".join(m_lines) + "\n")

# 3. updates
upd_path = os.path.join(ROOT, "data", "updates.yaml")
if os.path.exists(upd_path):
    upd_data = yaml.safe_load(open(upd_path, encoding="utf-8"))
    u_as_of = upd_data.get("as_of", "")
    u_lines = [f"# CS2 版本更新与生态里程碑（2023–2026）\n",
               f"> {upd_data.get('note', '')}（核验日期：{u_as_of}）\n",
               "| 日期 | 标题 | 类别 | 内容摘要 | 影响 | 置信度 | 来源 |", "|---|---|---|---|---|---|---|"]
    for ms in upd_data.get("milestones", []):
        sources = " · ".join(f"[资料 {i}]({url})" if url.startswith("https://") else esc(escape(url))
                             for i, url in enumerate(ms["sources"], 1))
        u_lines.append(f"| <span id='{anchor_id(ms['id'])}'>{esc(ms['date'])}</span> | {esc(ms['title'])} | {esc(ms['category'])} | {esc(ms['summary'])} | {esc(ms['impact'])} | {esc(ms['confidence'])} | {sources} |")
        text = (f"【版本更新史 / {ms['date']} {ms['title']}】分类：{ms['category']}。"
                f"内容：{ms['summary']} 影响：{ms['impact']}（置信度：{ms['confidence']}，整理于 {u_as_of}）")
        add(ms["id"], "update", f"{ms['date']} {ms['title']}", text,
            {"date": str(ms["date"]), "category": ms["category"], "confidence": ms["confidence"],
             "as_of": str(u_as_of), "sources": ms["sources"]})
    open(os.path.join(refdir, "updates.md"), "w", encoding="utf-8").write("\n".join(u_lines) + "\n")

patches = json.loads(Path(ROOT, "data/patch_notes.json").read_text(encoding="utf-8"))
PATCH_REVIEW_PAGES = {
    "map": ("gameplay/02-map-callouts.md", "newbie/03-rank-and-maps.md", "gameplay/07-map-tactics.md"),
    "weapons": ("gameplay/01-weapons-and-gear.md", "reference/weapons.md"),
    "economy": ("newbie/02-economy-and-rules.md", "gameplay/01-weapons-and-gear.md"),
    "anti-cheat": ("gameplay/06-core-mechanics-and-anticheat.md", "trading/02-steam-rules-and-account-safety.md"),
    "trade": ("trading/02-steam-rules-and-account-safety.md", "trading/03-platforms-and-scam-prevention.md", "trading/04-patterns-and-collections.md")
}
p_lines = ["# Valve 官方补丁日志\n",
           f"最近一期发布于 {patches['as_of']}（UTC）。以下为 Steam 官方补丁的英文原文节选。"
           "完整改动见每条公告，已整理的中文说明见[版本里程碑](updates.md)。\n"]
for note in patches["notes"]:
    cid = f"patch-{note['gid']}"
    title = f"{note['date']} · {note['title']}"
    topics = note.get("impact_topics", [])
    review_pages = sorted({page for topic in topics for page in PATCH_REVIEW_PAGES.get(topic, ())})
    review_text = "、".join(review_pages) if review_pages else "通用版本记录"
    # Raw HTML text nodes keep external excerpts literal, including Markdown punctuation.
    p_lines.extend([f"## {note['date']} {{ #{cid} }}\n",
                    f"<p><strong>{escape(note['title'])}</strong></p>\n",
                    f"<p lang=\"en\">{escape(note['content_excerpt'])}</p>\n",
                    f"<p>建议复核：{escape('、'.join(topics) or '通用版本记录')}</p>\n",
                    f"<p>建议回写页面：{escape(review_text)}</p>\n",
                    f'<p><a href="{escape(note["url"], quote=True)}">Steam 公告全文</a></p>\n'])
    add(cid, "patch", title, f"【CS2 官方补丁 / {note['date']}】{note['title']}。"
        f"Valve 英文原文节选：{note['content_excerpt']}。主题：{'、'.join(topics) or '通用版本记录'}。"
        f"建议回写页面：{'、'.join(review_pages) or '通用版本记录'}。",
        {"as_of": note["date"], "gid": note["gid"], "impact_topics": topics,
         "review_pages": review_pages, "sources": [note["url"]]})
(wiki / REF_PAGES["patch"]).write_text("\n".join(p_lines), encoding="utf-8")

# 4. official VRS snapshot
snapshot = json.loads(Path(ROOT, "data/vrs.json").read_text(encoding="utf-8"))
vrs_date = snapshot["as_of"]
v_lines = ["# Valve 战队排名（VRS）\n",
           f"榜单日期 **{vrs_date}**。下表列出全球和各赛区前 {snapshot['limit']} 名，队员为该期榜单登记阵容。\n"]
regions = {"global": "全球", "europe": "欧洲", "americas": "美洲", "asia": "亚洲"}
for key, label in regions.items():
    standing = snapshot["standings"][key]
    url = standing["source_url"]
    v_lines.extend([f"## {label}榜 {{ #{key} }}\n",
                    f"本期共 {standing['total']} 支队伍。[查看 Valve 完整榜单]({url})\n",
                    "| 排名 | 战队 | 积分 | 阵容 |", "| ---: | --- | ---: | --- |"])
    for team in standing["teams"]:
        rank, name, points = team["rank"], team["team"], team["points"]
        roster = "、".join(team["roster"])
        v_lines.append(f"| {rank} | <span id='{key}-{rank}'>{esc(escape(name))}</span> | {points} | {esc(escape(roster))} |")
        title = f"{name} · VRS {label}榜第 {rank} 名"
        add(f"vrs-{key}-{rank}", "vrs", title,
            f"Valve 战队排名（VRS，{vrs_date}）：{name} 排名{label}第 {rank}，积分 {points}。队员：{roster}。",
            {"as_of": vrs_date, "region": key, "source_url": url, "path": f"reference/vrs.md#{key}-{rank}"})
    v_lines.append("")
(wiki / "reference/vrs.md").write_text("\n".join(v_lines), encoding="utf-8")

# Practice references use one heading and one independently retrievable chunk per record.
def grouped(rows, field):
    groups = defaultdict(list)
    for row in rows:
        groups[row[field]].append(row)
    return groups.items()


lineups = yaml.safe_load(Path(ROOT, "data/lineups.yaml").read_text(encoding="utf-8"))
map_names = {mp["name"]: mp["zh_name"] for mp in map_data["maps"]}
as_of = str(lineups["as_of"])
lines = ["# CS2 地图道具投掷点位\n", f"资料核对日期：{as_of}。{lineups['note']}\n",
         f"{lineups['jumpthrow']} [跳投与练习方法](../gameplay/03-utility-lineups.md)\n"]
for map_name, records in grouped(lineups["lineups"], "map"):
    label = f"{map_name}（{map_names[map_name]}）"
    lines.append(f"## {label}\n")
    for row in records:
        title = f"{label} · {row['name']}"
        lines.extend([f"### {escape(row['name'])} {{ #{anchor_id(row['id'])} }}\n",
                      f"{row['side']} 方 · {row['utility']}\n",
                      f"1. **站位**　{escape(row['start'])}",
                      f"2. **瞄点**　{escape(row['aim'])}",
                      f"3. **投法**　{escape(row['throw'])}\n",
                      f"**落点效果**　{escape(row['effect'])}\n",
                      f"**易错处**　{escape(row['mistake'])}\n", source_links(row["sources"]) + "\n"])
        text = (f"【游戏道具点位 / {title}】{row['side']} 方使用{row['utility']}。"
                f"站位：{row['start']} 瞄点：{row['aim']} 投法：{row['throw']} "
                f"落点效果：{row['effect']} 易错处：{row['mistake']}（资料核对于 {as_of}）")
        add(row["id"], "lineup", title, text, {"map": map_name, "side": row["side"],
            "utility": row["utility"], "sources": row["sources"], "as_of": as_of})
(wiki / REF_PAGES["lineup"]).write_text("\n".join(lines), encoding="utf-8")

commands = yaml.safe_load(Path(ROOT, "data/commands.yaml").read_text(encoding="utf-8"))
as_of = str(commands["as_of"])
lines = ["# CS2 控制台指令速查\n", f"资料核对日期：{as_of}。{commands['note']}\n",
         "[打开控制台、配置文件与启动项说明](../gameplay/04-config-and-console.md)\n"]
for category, records in grouped(commands["commands"], "category"):
    lines.append(f"## {category}\n")
    for row in records:
        title = f"{row['name']} · {row['purpose']}"
        lines.extend([f"### `{row['name']}` {{ #{anchor_id(row['id'])} }}\n",
                      f"{escape(row['purpose'])}\n", f"示例：`{row['example']}`\n",
                      f"适用范围：{escape(row['scope'])}\n"])
        note = row.get("notes", "")
        if note:
            lines.append(f"{escape(note)}\n")
        lines.append(source_links(row["sources"]) + "\n")
        text = (f"【CS2 控制台 / {category} / {row['name']}】{row['purpose']} "
                f"输入示例：{row['example']}。适用范围：{row['scope']} {note}（资料核对于 {as_of}）")
        add(row["id"], "command", title, text, {"category": category, "name": row["name"],
            "sources": row["sources"], "as_of": as_of})
(wiki / REF_PAGES["command"]).write_text("\n".join(lines), encoding="utf-8")

# Selected case and collection records retain the wear caps for each individual finish.
skins_index = json.loads(Path(ROOT, "data/collections_index.json").read_text(encoding="utf-8"))
as_of, sources = skins_index["as_of"], skins_index["sources"]
lines = ["# 武器箱与收藏品的皮肤归属及磨损范围\n",
         f"ByMykel/CSGO-API 社区数据快照日期为 **{as_of}**。本页精选武器箱与收藏品，"
         "列出其中的隐秘级武器，以及武器箱单独列出的稀有特殊物品（刀具或手套）。"
         "float 上下限是各涂装的磨损设定，原版刀具按上游空值标记。\n",
         f"[上游中文数据]({sources['skins']}) · [ByMykel 的 MIT 许可]({skins_index['license_url']})\n"]
for record in skins_index["records"]:
    cid, name = record["id"], record["name"]
    is_case = record["kind"] == "case"
    title = f"{name}（{record['name_en']}）" if is_case else name
    intro = f"{name}于 {record['release_year']} 年上线。"
    if is_case:
        intro += f"箱中的隐秘级武器归入{record['collection_name']}。"
    lines.extend([f"## {escape(title)} {{ #{anchor_id(cid)} }}\n", intro + "\n"])
    record_sources = [sources["crates" if is_case else "collections"], sources["skins"], sources["english"]]
    if is_case:
        record_sources.append(record["release_source"])
    meta = {"as_of": as_of, "kind": record["kind"], "release_year": record["release_year"], "sources": record_sources}
    stamp = f"（ByMykel/CSGO-API，{as_of}）"
    families = "、".join(dict.fromkeys(s["name"].split("（★）")[0] for s in record.get("rare_special", [])))
    for field, category in (("covert", "隐秘级武器"), ("rare_special", "稀有特殊物品")):
        if field not in record:
            continue
        rare = field == "rare_special"
        chunk_id = f"{cid}-rare" if rare else cid
        if rare:
            lines.append(f"### 稀有特殊物品 {{ #{anchor_id(chunk_id)} }}\n")
        lines.extend([f"| {category} | 磨损区间（float） |", "| --- | --- |"])
        items, short_names = [], []
        for skin in record[field]:
            label = skin["name"]
            if skin.get("name_en"):
                label += f"（{skin['name_en']}）"
            if skin.get("phase"):
                label += f"（{skin['phase']}）"
            wear = ("原版，未列磨损上下限" if skin["min_float"] is None else
                    f"{skin['min_float']}–{skin['max_float']}")
            lines.append(f"| {esc(escape(label))} | {wear} |")
            items.append(f"{label}（{wear}）")
            if not rare:
                model = skin["name_en"].partition(" | ")[0]
                short_names.append(f"{model} {skin['name'].partition(' | ')[2]}")
        lines.extend(["", source_links(record_sources) + "\n"])
        if rare:
            chunk_title = f"{name} · {families}的涂装与磨损"
            text = f"【{title} / {category}】各款{families}的磨损区间为" + "、".join(items) + "。"
        else:
            names = "、".join(short_names)
            chunk_title = f"{names} · {name}"
            text = f"【饰品归属 / {title}】{names}出自{name}。{intro}隐秘级武器的磨损区间为" + "、".join(items) + "。"
            if families:
                text += f"同箱的稀有特殊物品包括{families}。"
        add(chunk_id, "collection", chunk_title, text + stamp, dict(meta))
(wiki / REF_PAGES["collection"]).write_text("\n".join(lines), encoding="utf-8")

# 6. Team and player profiles from an auditable VRS snapshot.
teams_data = yaml.safe_load(Path(ROOT, "data/teams.yaml").read_text(encoding="utf-8"))
team_as_of = str(teams_data["as_of"])
team_lines = ["# CS2 战队与选手档案\n",
              f"> 资料快照：{team_as_of}。{teams_data['note']}\n",
              source_links(teams_data["sources"]) + "\n",
              "| 战队 | 别名 | 地区 | 国家/地区 | VRS 全球 | VRS 亚洲 | 积分 | 当前快照阵容 |",
              "|---|---|---|---|---:|---:|---:|---|"]
for team in teams_data["teams"]:
    global_rank = "—" if team.get("vrs_global_rank") is None else team["vrs_global_rank"]
    asia_rank = "—" if team.get("vrs_asia_rank") is None else team["vrs_asia_rank"]
    roster = "、".join(team["roster"])
    team_lines.append(
        f"| <span id='{anchor_id(team['id'])}'>{esc(team['name'])}</span> | {esc('、'.join(team['aliases']))} | "
        f"{esc(team['region'])} | {esc(team['country'])} | {global_rank} | {asia_rank} | {team['points']} | {esc(roster)} |"
    )
    team_lines.extend([f"\n## {esc(team['name'])}（{esc('、'.join(team['aliases']))}） {{ #{anchor_id(team['id'])}-profile }}\n",
                       f"- 地区：{esc(team['region'])} · 国家/地区：{esc(team['country'])}",
                       f"- VRS 快照：全球第 {global_rank} 名、亚洲第 {asia_rank} 名、{team['points']} 分",
                       f"- 阵容：{esc(roster)}",
                       f"- 档案：{esc(team['profile'])}",
                       f"- Major/赛事履历：{esc(team['major_history'])}",
                       source_links(team["sources"]) + "\n"])
    add(team["id"], "team", f"{team['name']}（{'、'.join(team['aliases'])}）",
        f"【战队档案 / {team['name']}】别名：{'、'.join(team['aliases'])}。{team['profile']} VRS {team_as_of} 快照：{team['region']}赛区，"
        f"全球排名 {global_rank}，亚洲排名 {asia_rank}，积分 {team['points']}，登记阵容为{roster}。"
        f"Major/赛事履历：{team['major_history']}（资料核验于 {team_as_of}）",
        {"region": team["region"], "country": team["country"], "as_of": team_as_of,
         "vrs_global_rank": team.get("vrs_global_rank"), "vrs_asia_rank": team.get("vrs_asia_rank"),
         "sources": teams_data["sources"] + team["sources"]})
asia = {team["name"]: team for team in teams_data["teams"] if team.get("vrs_asia_rank") is not None}
if {"Lynn Vision", "TYLOO", "Rare Atom"} <= asia.keys():
    comparison = (
        f"【亚洲 VRS 对比 / {team_as_of}】2026-11-02 Valve 亚洲 VRS 中，Lynn Vision（LVG）排名第 {asia['Lynn Vision']['vrs_asia_rank']}、"
        f"积分 {asia['Lynn Vision']['points']}，TYLOO（天禄）排名第 {asia['TYLOO']['vrs_asia_rank']}、积分 {asia['TYLOO']['points']}，"
        f"Rare Atom（RA）排名第 {asia['Rare Atom']['vrs_asia_rank']}、积分 {asia['Rare Atom']['points']}。"
        "因此 Lynn Vision 的排名高于 TYLOO，TYLOO 高于 Rare Atom。"
    )
    team_lines.extend(["\n## 亚洲 VRS 对比（2026-11-02） { #team-asia-vrs-comparison }\n",
                       "Lynn Vision（LVG）第 5、TYLOO（天禄）第 6、Rare Atom（RA）第 13。排名顺序为 Lynn Vision 高于 TYLOO，TYLOO 高于 Rare Atom。\n"])
    add("team-asia-vrs-comparison", "team", "亚洲 VRS 战队排名对比",
        comparison, {"region": "Asia", "as_of": team_as_of, "sources": teams_data["sources"]})
(wiki / REF_PAGES["team"]).write_text("\n".join(team_lines) + "\n", encoding="utf-8")

with open(os.path.join(OUT, "corpus.jsonl"), "w", encoding="utf-8") as fh:
    for c in corpus:
        fh.write(json.dumps(c, ensure_ascii=False) + "\n")
from collections import Counter
cnt = Counter(c["type"] for c in corpus)
report.insert(0, f"# 构建报告\n\n语料块：{dict(cnt)}，共 {len(corpus)}\n")
open(os.path.join(OUT, "build_report.md"), "w", encoding="utf-8").write("\n".join(report))
print("\n".join(report))

