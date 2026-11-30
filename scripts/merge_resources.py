"""Merge the 3 source docs (glm/) into data/resources.yaml (+csv, conflicts report).

Usage: python scripts/merge_resources.py
Manual corrections live in data/overrides.yaml and are applied last, so the
merge is reproducible.
"""
import re, sys, csv, os, json
import docx, openpyxl, yaml

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "docs", "glm")
OUT = os.path.join(ROOT, "data")
os.makedirs(OUT, exist_ok=True)

F = ["name", "url", "category_src", "tagline", "use", "key_params", "features",
     "language", "risk", "as_of", "link_status", "audience"]
CN = {"条目名称": "name", "官方网址": "url", "所属分类": "category_src", "一句话定位": "tagline",
      "主要用途": "use", "关键参数": "key_params", "特色功能": "features", "语言": "language",
      "风险标注": "risk", "时效标注": "as_of", "链接状态": "link_status", "适用人群": "audience"}

# ---------- load ----------
def load_docx():
    d = docx.Document(os.path.join(SRC, "CS2知识库资源条目集.docx"))
    out = []
    for t in d.tables[3:]:
        row = {r.cells[0].text.strip(): r.cells[1].text.strip() for r in t.rows if len(r.cells) >= 2}
        if "条目名称" in row:
            out.append({CN[k]: v for k, v in row.items() if k in CN})
    return out

def load_xlsx():
    wb = openpyxl.load_workbook(os.path.join(SRC, "CS2知识库资源扩充清单.xlsx"), data_only=True)
    out = []
    for ws in wb.worksheets[1:]:
        hdr = None
        for r in ws.iter_rows(values_only=True):
            r = list(r)[1:]
            if r and r[0] == "条目名称":
                hdr = [CN[h] for h in r]; continue
            if hdr and r[0] and r[1]:
                e = {k: ("" if v is None else str(v)) for k, v in zip(hdr, r)}
                e["_sheet"] = ws.title
                out.append(e)
    return out

# ---------- keys ----------
SEPARATE_WORDS = ["API", "接口", "Checker", "检视", "终端", "数据面板", "APP", "5EPlay", "直播",
                  "CS2 内容区", "CS2 区", "Float Checker", "扩展", "aim_botz", "Yprac", "crashz"]
def host_key(url, name):
    u = (url or "").strip()
    u = re.sub(r"https?://", "", u).replace("www.", "")
    u = re.split(r"[（(]", u)[0].strip()
    nname = re.sub(r"[\s·_\-（）()]|地图|训练图|系列", "", name.lower())
    if not u or not re.match(r"^[a-z0-9.\-/@_]+$", u) or u in ("steamcommunity.com", "youtube.com"):
        return "name:" + nname
    if u.rstrip("/") == "csgotrader.app":
        # Both source documents describe the same browser extension.
        return "csgotrader.app"
    if any(w.lower() in name.lower() for w in SEPARATE_WORDS):
        # B站 区 pages are the same resource across sources
        if "bilibili" in u and "直播" not in name:
            return "bilibili.com"
        return "name:" + nname
    if any(h in u for h in ("github.com", "youtube.com", "reddit.com", "store.steampowered.com", "steamcommunity.com", "liquipedia.net")):
        u = u.rstrip("/")
        if "github.com" in u:
            u = u.replace("laihoe/demoparser", "laihoe/demoparser")
        return u.lower()
    return u.split("/")[0].lower()

NAME_ALIASES = {"网易buff": "buff.163.com"}

# ---------- taxonomy ----------
TAXONOMY = {
    "official": "官方资料源", "esports": "电竞赛事与资讯", "market": "饰品经济·交易平台",
    "pricing": "饰品经济·行情与检视", "risky": "饰品经济·高风险类别", "match": "对战平台",
    "learn": "机制与攻略", "analytics": "数据分析与复盘", "dev": "开发者与API", "community": "社区与内容",
}
def classify(e):
    cs = " ".join([e.get("category_src", ""), e.get("_sheet", "")])
    n = e["name"]
    if any(w in cs for w in ("开箱类", "充值类", "商人工具")): return "risky"
    if any(w in n for w in ("API", "接口")) or "开发者与API" in cs or "开发者 API" in cs: return "dev"
    if any(w in cs for w in ("官方资料源",)): return "official"
    if any(w in cs for w in ("对战",)): return "match"
    if any(w in cs for w in ("交易平台",)): return "market"
    if any(w in cs for w in ("行情", "磨损")): return "pricing"
    if any(w in cs for w in ("赛事", "直播")): return "esports"
    if any(w in cs for w in ("数据分析", "数据工具", "开源")): return "analytics"
    if any(w in cs for w in ("训练与教学", "百科与设置")): return "learn"
    if "社区" in cs: return "community"
    return "community"

def slug(s):
    s = re.sub(r"https?://", "", s).replace("www.", "")
    s = re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    return s or "x"

# ---------- merge ----------
def main():
    docs, xls = load_docx(), load_xlsx()
    merged = {}
    for src, lst in (("条目集docx", docs), ("清单xlsx", xls)):
        for e in lst:
            k = NAME_ALIASES.get(re.sub(r"[\s]", "", e["name"].lower()), None) or host_key(e["url"], e["name"])
            m = merged.setdefault(k, {"_k": k, "names": [], "per_src": {}, "cats": set(), "taxon": set(), "sheets": set()})
            if e["name"] not in m["names"]:
                m["names"].append(e["name"])
            m["per_src"][src] = e
            m["cats"].add(e.get("category_src", ""))
            m["taxon"].add(classify(e))
            if e.get("_sheet"): m["sheets"].add(e["_sheet"])

    resources, conflicts, used_ids = [], [], set()
    for k, m in merged.items():
        ps = m["per_src"]
        d, x = ps.get("条目集docx"), ps.get("清单xlsx")
        base = x or d
        rid = "res-" + slug(base["url"] if re.match(r"^[a-z0-9.]", base["url"].replace("www.", "")) else m["names"][0])
        if rid in used_ids:
            rid += "-" + slug(m["names"][0])
        used_ids.add(rid)
        r = {"id": rid, "name": m["names"][0], "aliases": m["names"][1:],
             "url": (d or x)["url"], "taxonomy": sorted(m["taxon"])[0], "tags": sorted(m["taxon"] - {sorted(m["taxon"])[0]}),
             "category_src": sorted(c for c in m["cats"] if c), "sources": sorted(ps.keys())}
        for f in F[3:]:
            vals = {s: (e.get(f) or "").strip() for s, e in ps.items() if (e.get(f) or "").strip()}
            uniq = set(vals.values())
            if len(uniq) <= 1:
                r[f] = next(iter(uniq), "")
            else:
                r[f] = vals.get("清单xlsx") or vals.get("条目集docx")
                r[f + "_alt"] = vals
                if f in ("key_params",):
                    conflicts.append((rid, r["name"], f, vals))
        r["review"] = "conflict" if any(c[0] == rid for c in conflicts) else "ok"
        if "待复核" in r.get("link_status", "") or "存疑" in r.get("link_status", ""):
            r["review"] = "needs_review"
        resources.append(r)

    # overrides
    ov_path = os.path.join(OUT, "overrides.yaml")
    if os.path.exists(ov_path):
        ov = yaml.safe_load(open(ov_path, encoding="utf-8")) or {}
        idx = {r["id"]: r for r in resources}
        for rid, patch in (ov.get("patch") or {}).items():
            if rid not in idx:
                print("WARN override id not found:", rid); continue
            idx[rid].update(patch)
        for new in ov.get("add") or []:
            resources.append(new)
        for rid in ov.get("remove") or []:
            resources[:] = [r for r in resources if r["id"] != rid]

    resources.sort(key=lambda r: (r["taxonomy"], r["id"]))
    with open(os.path.join(OUT, "resources.yaml"), "w", encoding="utf-8") as fh:
        yaml.safe_dump({"taxonomy": TAXONOMY, "resources": resources}, fh, allow_unicode=True, sort_keys=False, width=1000)
    cols = ["id", "name", "url", "taxonomy", "tags", "tagline", "use", "key_params", "features", "language", "risk", "as_of", "link_status", "audience", "review", "sources", "verified_note", "review_sources"]
    with open(os.path.join(OUT, "resources.csv"), "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh); w.writerow(cols)
        for r in resources:
            w.writerow([";".join(r[c]) if isinstance(r.get(c), list) else r.get(c, "") for c in cols])
    with open(os.path.join(OUT, "conflicts.md"), "w", encoding="utf-8") as fh:
        fh.write("# 合并冲突清单（自动生成）\n\n以下保留两份历史材料的原始字段差异。已有本轮核查依据的记录同时列出现行口径。\n\n")
        final = {r["id"]: r for r in resources}
        for rid, n, f, vals in conflicts:
            fh.write(f"## {n} (`{rid}`) · 字段 `{f}`\n")
            for s, v in vals.items():
                fh.write(f"- **{s}**：{v}\n")
            current = final.get(rid, {})
            if current.get("review_sources"):
                fh.write(f"- **核查结果（{current['as_of']}，{current['review']}）**：{current[f]}\n")
                for i, url in enumerate(current["review_sources"], 1):
                    fh.write(f"- [一手来源 {i}]({url})\n")
            fh.write("\n")
        both = [r for r in resources if len(r.get("sources", [])) == 2]
        fh.write(f"\n---\n统计：合并后 {len(resources)} 条；两源都有 {len(both)}；仅 docx {sum(1 for r in resources if r.get('sources') == ['条目集docx'])}；仅 xlsx {sum(1 for r in resources if r.get('sources') == ['清单xlsx'])}。\n")
    from collections import Counter
    print("docx", len(docs), "xlsx", len(xls), "merged", len(resources), "conflict fields", len(conflicts))
    print(Counter(r["taxonomy"] for r in resources))

main()


