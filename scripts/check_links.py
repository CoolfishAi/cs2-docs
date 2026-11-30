"""Batch link checker. Usage: python scripts/check_links.py
Reads data/resources.yaml, writes data/link_report.csv. Non-HTTP entries are skipped.
Anti-bot blocks (403/429/503) are reported as 'blocked', NOT as dead - verify manually."""
import re, csv, os, sys, yaml, requests
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlsplit
sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
res = yaml.safe_load(open(os.path.join(ROOT, "data", "resources.yaml"), encoding="utf-8"))["resources"]
H = {"User-Agent": "Mozilla/5.0 (cs2-kb-linkcheck)"}

def norm(u):
    u = re.split(r"[（(]", u)[0].strip()
    if not re.match(r"^[A-Za-z0-9.\-/@_:%?=&]+$", u) or "." not in u:
        return None
    return u if u.startswith("http") else "https://" + u

def check(r):
    u = norm(r["url"])
    if not u: return (r["id"], r["url"], "skip", "")
    try:
        with requests.get(u, headers=H, timeout=15, allow_redirects=True, stream=True) as resp:
            c = resp.status_code
            if resp.history and urlsplit(resp.url).hostname.removeprefix("www.") != urlsplit(u).hostname.removeprefix("www."):
                return (r["id"], u, "redirect", f"{resp.history[0].status_code} → {resp.url} ({c})")
            st = "ok" if c < 400 else ("blocked" if c in (401, 403, 429, 503) else "dead")
            return (r["id"], u, st, c)
    except Exception as e:
        return (r["id"], u, "error", type(e).__name__)

with ThreadPoolExecutor(12) as ex:
    rows = list(ex.map(check, res))
with open(os.path.join(ROOT, "data", "link_report.csv"), "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f); w.writerow(["id", "url", "status", "detail"]); w.writerows(rows)
from collections import Counter
print(Counter(r[2] for r in rows))
for r in rows:
    if r[2] in ("dead", "error"): print(r)
