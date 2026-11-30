"""Check resource URLs and write dated HTTP observations to data/link_report.csv."""

import csv
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit

import requests
import yaml

DATA = Path(__file__).resolve().parents[1] / "data"
HEADERS = {"User-Agent": "Mozilla/5.0 (cs2-kb-linkcheck)"}


def normalize(raw):
    url = re.split(r"[（(]", raw, maxsplit=1)[0].strip()
    if not re.fullmatch(r"[A-Za-z0-9.\-/@_:%?=&]+", url) or "." not in url:
        return None
    if "://" not in url:
        url = "https://" + url
    parsed = urlsplit(url)
    return url if parsed.scheme in ("https", "http") and parsed.hostname else None


def check(url):
    try:
        with requests.get(url, headers=HEADERS, timeout=15, stream=True) as response:
            code = response.status_code
            original_host = urlsplit(url).hostname.removeprefix("www.")
            final_host = urlsplit(response.url).hostname.removeprefix("www.")
            moved = bool(response.history) and original_host != final_host
            detail = f"{response.history[0].status_code} → {response.url} ({code})" if moved else str(code)
            if code in (401, 403, 429, 503):
                return "blocked", detail
            if code in (404, 410):
                return "dead", detail
            if code >= 400:
                return "error", detail
            return ("redirect" if moved else "ok"), detail
    except requests.RequestException as exc:
        return "error", type(exc).__name__


def main():
    resources = yaml.safe_load((DATA / "resources.yaml").read_text(encoding="utf-8"))["resources"]
    checked_on = datetime.now(timezone.utc).date().isoformat()
    urls = [normalize(resource["url"]) for resource in resources]
    unique_urls = list(dict.fromkeys(url for url in urls if url))
    with ThreadPoolExecutor(max_workers=12) as pool:
        results = dict(zip(unique_urls, pool.map(check, unique_urls)))

    counts = Counter()
    with (DATA / "link_report.csv").open("w", encoding="utf-8-sig", newline="") as output:
        writer = csv.writer(output)
        writer.writerow(["id", "url", "status", "detail", "checked_on_utc"])
        for resource, url in zip(resources, urls):
            status, detail = results.get(url, ("skip", ""))
            writer.writerow([resource["id"], url or resource["url"], status, detail, checked_on])
            counts[status] += 1
    print(f"{checked_on} UTC | {len(resources)} resources | {len(unique_urls)} distinct URLs")
    print(" | ".join(f"{status}: {count}" for status, count in sorted(counts.items())))


if __name__ == "__main__":
    main()
