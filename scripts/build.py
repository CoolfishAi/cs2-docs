"""Build Wiki pages + RAG corpus from content/ and data/.
Usage: python scripts/build.py
Outputs: build/wiki/**.md, build/corpus.jsonl, build/build_report.md
"""
import os, re, sys, json, glob, shutil, yaml
sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "build")
shutil.rmtree(OUT, ignore_errors=True)
os.makedirs(os.path.join(OUT, "wiki"))

data = yaml.safe_load(open(os.path.join(ROOT, "data", "resources.yaml"), encoding="utf-8"))
RES = {r["id"]: r for r in data["resources"]}
TAX = data["taxonomy"]
facts = yaml.safe_load(open(os.path.join(ROOT, "data", "facts.yaml"), encoding="utf-8"))["facts"]
gloss = yaml.safe_load(open(os.path.join(ROOT, "content", "glossary.yaml"), encoding="utf-8"))["terms"]
report, corpus = [], []

def add(cid, ctype, title, text, meta):
    corpus.append({"id": cid, "type": ctype, "title": title, "text": text.strip(), "meta": meta})

# ---- articles ----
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
            f"- [{RES[r]['name']}](https://{re.sub('^https?://','',RES[r]['url']).split('（')[0]}) — {RES[r].get('tagline','')}"
            for r in fm["related_resources"] if r in RES)
    meta_line = f"\n\n---\n*核验日期：{fm['as_of']} · 置信度：{fm['confidence']} · 易变性：{fm['volatility']}*"
    if fm.get("disclaimer"):
        meta_line += f"\n\n> {fm['disclaimer']}"
    dest = os.path.join(OUT, "wiki", rel)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, "w", encoding="utf-8").write(body.strip() + rel_md + meta_line + "\n")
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
             "volatility": fm["volatility"], "tags": fm.get("tags", []), "path": rel.replace("\\", "/")})

# ---- glossary ----
for t in gloss:
    add(f"term-{t['term']}", "glossary", t["term"],
        f"术语「{t['term']}」（{t['en']}，{t['zh']}）：{t['def']}", {"scenario": t["scenario"]})

# ---- facts ----
for f in facts:
    add(f["id"], "fact", f["topic"], f"【{f['topic']}｜核验于 {f['as_of']}】{f['statement']}",
        {"as_of": str(f["as_of"]), "refresh": f.get("refresh", ""), "sources": f.get("sources", [])})

# ---- resources ----
resdir = os.path.join(OUT, "wiki", "resources")
os.makedirs(resdir, exist_ok=True)
bytax = {}
for r in data["resources"]:
    bytax.setdefault(r["taxonomy"], []).append(r)
    parts = [f"「{r['name']}」是{r.get('tagline') or r.get('use','')}。官方入口：{r['url']}。分类：{TAX.get(r['taxonomy'], r['taxonomy'])}。"]
    if r.get("use"): parts.append(f"主要用途：{r['use']}。")
    if r.get("key_params"): parts.append(f"关键参数：{r['key_params']}。")
    if r.get("features"): parts.append(f"特色：{r['features']}。")
    if r.get("risk"): parts.append(f"风险提示：{r['risk']}。")
    if r.get("as_of"): parts.append(f"时效：{r['as_of']}。")
    if r.get("review") in ("needs_review", "conflict"): parts.append("（该条目数据待复核。）")
    add(r["id"], "resource", r["name"], "".join(parts),
        {"taxonomy": r["taxonomy"], "review": r.get("review"), "url": r["url"]})
for tx, lst in bytax.items():
    lines = [f"# {TAX.get(tx, tx)}\n", "| 名称 | 网址 | 定位 | 关键参数 | 风险 | 状态 |", "|---|---|---|---|---|---|"]
    for r in lst:
        c = lambda s: (s or "").replace("|", "\\|").replace("\n", " ")
        lines.append(f"| {c(r['name'])} | {c(r['url'])} | {c(r.get('tagline'))} | {c(r.get('key_params'))} | {c(r.get('risk'))} | {r.get('review')} |")
    open(os.path.join(resdir, f"{tx}.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")

# ---- reference data: weapons / maps / updates ----
refdir = os.path.join(OUT, "wiki", "reference")
os.makedirs(refdir, exist_ok=True)
esc = lambda s: ("" if s is None else str(s)).replace("|", "\\|").replace("\n", " ")

# 1. weapons
wpn_path = os.path.join(ROOT, "data", "weapons.yaml")
if os.path.exists(wpn_path):
    wpn_data = yaml.safe_load(open(wpn_path, encoding="utf-8"))
    w_as_of = wpn_data.get("as_of", "")
    CAT_CN = {"rifle": "步枪", "sniper": "狙击枪", "pistol": "手枪", "smg": "冲锋枪", "shotgun": "霰弹枪", "mg": "机枪"}
    w_lines = [f"# CS2 武器、投掷物与装备数据表\n", f"> {wpn_data.get('note', '')}（核验日期：{w_as_of}）\n",
               "## 武器\n", "| 武器 | 中文名 | 类别 | 阵营 | 价格 | 击杀奖励 | 基础伤害 | 穿甲率 | 射速(RPM) | 弹匣 | 特点 |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for w in wpn_data.get("weapons", []):
        cat_zh = CAT_CN.get(w["category"], w["category"])
        rpm_txt = f"{w['rpm']} RPM" if w.get("rpm") else "—"
        w_lines.append(f"| {esc(w['name'])} | {esc(w['zh_name'])} | {cat_zh} | {esc(w['side'])} | ${w['price']:,} | ${w['kill_reward']} | {esc(w['damage'])} | {esc(w['armor_pen'])} | {rpm_txt} | {w['mag']} 发 | {esc(w['notes'])} |")
        rpm_part = f"射速 {w['rpm']} RPM，" if w.get("rpm") else ""
        text = (f"【武器数据 / {w['name']}（{w['zh_name']}）】{w['name']}（{w['zh_name']}，{w['side']} 方{cat_zh}）："
                f"价格 ${w['price']:,}，击杀奖励 ${w['kill_reward']}，基础身体伤害 {w['damage']}，穿甲率 {w['armor_pen']}，"
                f"{rpm_part}弹匣容量 {w['mag']} 发。特点：{w['notes']}（核验于 {w_as_of}）")
        add(w["id"], "weapon", f"{w['name']}（{w['zh_name']}）", text,
            {"category": w["category"], "side": w["side"], "price": w["price"], "as_of": str(w_as_of)})

    w_lines.extend(["\n## 投掷物\n", "| 道具 | 中文名 | 阵营 | 价格 | 持续时间 | 效果与机制 |", "|---|---|---|---|---|---|"])
    for g in wpn_data.get("grenades", []):
        w_lines.append(f"| {esc(g['name'])} | {esc(g['zh_name'])} | {esc(g['side'])} | ${g['price']} | {esc(g['duration'])} | {esc(g['effect'])} |")
        text = (f"【投掷物数据 / {g['name']}（{g['zh_name']}）】{g['name']}（{g['zh_name']}，{g['side']} 方）："
                f"价格 ${g['price']}，持续 {g['duration']}。效果：{g['effect']}（核验于 {w_as_of}）")
        add(g["id"], "weapon", f"{g['name']}（{g['zh_name']}）", text,
            {"category": "grenade", "side": g["side"], "price": g["price"], "as_of": str(w_as_of)})

    w_lines.extend(["\n## 护甲与装备\n", "| 装备 | 中文名 | 阵营 | 价格 | 作用与机制 |", "|---|---|---|---|---|"])
    for gr in wpn_data.get("gear", []):
        w_lines.append(f"| {esc(gr['name'])} | {esc(gr['zh_name'])} | {esc(gr['side'])} | ${gr['price']} | {esc(gr['effect'])} |")
        text = (f"【装备数据 / {gr['name']}（{gr['zh_name']}）】{gr['name']}（{gr['zh_name']}，{gr['side']} 方）："
                f"价格 ${gr['price']}。作用：{gr['effect']}（核验于 {w_as_of}）")
        add(gr["id"], "weapon", f"{gr['name']}（{gr['zh_name']}）", text,
            {"category": "gear", "side": gr["side"], "price": gr["price"], "as_of": str(w_as_of)})
    open(os.path.join(refdir, "weapons.md"), "w", encoding="utf-8").write("\n".join(w_lines) + "\n")

# 2. maps
map_path = os.path.join(ROOT, "data", "maps.yaml")
if os.path.exists(map_path):
    map_data = yaml.safe_load(open(map_path, encoding="utf-8"))
    m_as_of = map_data.get("as_of", "")
    m_lines = [f"# CS2 现役竞技地图与核心点位\n",
               f"> 当前口径：{map_data.get('active_duty_season', '')} · {map_data.get('note', '')}（核验日期：{m_as_of}）\n"]
    for mp in map_data.get("maps", []):
        m_lines.append(f"## {mp['name']}（{mp['zh_name']}）\n")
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
            {"pool": mp["pool"], "as_of": str(m_as_of)})
    open(os.path.join(refdir, "maps.md"), "w", encoding="utf-8").write("\n".join(m_lines) + "\n")

# 3. updates
upd_path = os.path.join(ROOT, "data", "updates.yaml")
if os.path.exists(upd_path):
    upd_data = yaml.safe_load(open(upd_path, encoding="utf-8"))
    u_as_of = upd_data.get("as_of", "")
    u_lines = [f"# CS2 版本更新与生态里程碑（2023–2026）\n",
               f"> {upd_data.get('note', '')}（核验日期：{u_as_of}）\n",
               "| 日期 | 标题 | 类别 | 内容摘要 | 影响 | 置信度 |", "|---|---|---|---|---|---|"]
    for ms in upd_data.get("milestones", []):
        u_lines.append(f"| {esc(ms['date'])} | {esc(ms['title'])} | {esc(ms['category'])} | {esc(ms['summary'])} | {esc(ms['impact'])} | {esc(ms['confidence'])} |")
        text = (f"【版本更新史 / {ms['date']} {ms['title']}】分类：{ms['category']}。"
                f"内容：{ms['summary']} 影响：{ms['impact']}（置信度：{ms['confidence']}，整理于 {u_as_of}）")
        add(ms["id"], "update", f"{ms['date']} {ms['title']}", text,
            {"date": str(ms["date"]), "category": ms["category"], "confidence": ms["confidence"], "as_of": str(u_as_of)})
    open(os.path.join(refdir, "updates.md"), "w", encoding="utf-8").write("\n".join(u_lines) + "\n")

with open(os.path.join(OUT, "corpus.jsonl"), "w", encoding="utf-8") as fh:
    for c in corpus:
        fh.write(json.dumps(c, ensure_ascii=False) + "\n")
from collections import Counter
cnt = Counter(c["type"] for c in corpus)
report.insert(0, f"# 构建报告\n\n语料块：{dict(cnt)}，共 {len(corpus)}\n")
open(os.path.join(OUT, "build_report.md"), "w", encoding="utf-8").write("\n".join(report))
print("\n".join(report))

