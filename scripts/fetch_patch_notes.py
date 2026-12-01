"""Fetch a rolling snapshot of Valve's English CS2 patch notes from Steam News."""
import json
import os
import re
import sys
import tempfile
import textwrap
from datetime import UTC, datetime
from html import unescape
from http.client import IncompleteRead
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

APP = 730
FEED = "steam_community_announcements"
LIMIT = 20
IMPACT_RULES = {
    "map": ("地图", "map", "cache", "mirage", "inferno", "dust", "nuke", "ancient", "anubis", "overpass"),
    "weapons": ("weapon", "rifle", "pistol", "damage", "ammo", "reload", "price", "grenade"),
    "economy": ("economy", "buy", "money", "reward", "loss bonus", "round win"),
    "anti-cheat": ("anti-cheat", "anticheat", "vac", "trusted", "cheat", "input automation"),
    "trade": ("trade", "market", "sticker", "souvenir", "inventory", "item")
}
URL = (f"https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid={APP}"
       f"&feeds={FEED}&tags=patchnotes&count={LIMIT}&maxlength=0")
OUTPUT = Path(__file__).resolve().parents[1] / "data" / "patch_notes.json"
MARKUP = re.compile(r"\[/?(?:p|list|\*|b|i|u|h[1-6]|url|quote|table|tr|td|hr|br|"
                    r"previewyoutube|img|video)(?:[=\s][^\]]*)?\]", re.I)


def excerpt(contents):
    plain = re.sub(r"\[(img|video|previewyoutube)\b[^\]]*\].*?\[/\1\]", " ", contents,
                   flags=re.I | re.S)
    plain = re.sub(r"\[/\*\]", " · ", plain)
    plain = MARKUP.sub(" ", re.sub(r"<[^>]+>", " ", plain)).replace(r"\[", "[")
    words = unescape(plain).strip(" \t\r\n·").split()
    snippet = " ".join(words[:24]).rstrip(" ·")
    if len(words) > 24:
        snippet += "…"
    return textwrap.shorten(snippet, width=165, placeholder="…")


def impact_topics(title, contents):
    """Return deterministic review topics for a patch note's searchable text."""
    haystack = f"{title} {contents}".lower()
    return [topic for topic, terms in IMPACT_RULES.items() if any(term in haystack for term in terms)]


def parse_feed(payload):
    feed = payload["appnews"]
    if feed["appid"] != APP or not isinstance(feed["newsitems"], list):
        raise ValueError("Unexpected Steam news feed")
    notes = {}
    for item in feed["newsitems"]:
        if (item["feedname"] != FEED or item["appid"] != APP
                or "patchnotes" not in item.get("tags", [])):
            continue
        gid, title, url = item["gid"], item["title"].strip(), item["url"]
        source = urlsplit(url)
        if (not re.fullmatch(r"[0-9]+", gid) or source.scheme != "https"
                or source.netloc not in {"steamstore-a.akamaihd.net", "store.steampowered.com",
                                        "steamcommunity.com"}):
            raise ValueError(f"Unexpected Steam patch identifier or URL: {gid}")
        timestamp = item["date"]
        date = datetime.fromtimestamp(timestamp, UTC).date().isoformat()
        summary = excerpt(item["contents"])
        if not title or not summary or timestamp <= 0:
            raise ValueError(f"Invalid patch note {gid}")
        note = {"gid": gid, "date": date, "timestamp": timestamp, "title": title, "url": url,
                "content_excerpt": summary, "impact_topics": impact_topics(title, item["contents"])}
        if gid in notes and notes[gid] != note:
            raise ValueError(f"Conflicting Steam records for {gid}")
        notes[gid] = note
    if not notes:
        raise ValueError("No official CS2 patch notes in response")
    return notes


def refresh(output=OUTPUT):
    request = Request(URL, headers={"User-Agent": "cs2-docs-patch-notes", "Accept-Language": "en"})
    with urlopen(request, timeout=30) as response:
        incoming = parse_feed(json.load(response))
    previous = json.loads(output.read_text(encoding="utf-8")) if output.exists() else None
    notes = {note["gid"]: note for note in previous["notes"]} if previous else {}
    if notes and max(n["timestamp"] for n in incoming.values()) < max(n["timestamp"] for n in notes.values()):
        raise ValueError("Steam returned an older release window")
    notes.update(incoming)
    latest = sorted(notes.values(), key=lambda n: (n["timestamp"], int(n["gid"])), reverse=True)[:LIMIT]
    snapshot = {"appid": APP, "source_url": URL, "as_of": latest[0]["date"], "notes": latest}
    if snapshot == previous:
        return False
    with tempfile.NamedTemporaryFile(dir=output.parent, delete=False) as staging:
        path = Path(staging.name)
    try:
        path.write_text(json.dumps(snapshot, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        os.replace(path, output)
    finally:
        path.unlink(missing_ok=True)
    return True


if __name__ == "__main__":
    try:
        changed = refresh()
    except (OSError, IncompleteRead, ValueError, KeyError, TypeError, OverflowError) as error:
        sys.exit(f"Patch notes update failed: {error}")
    print(f"{OUTPUT.name}: {'updated' if changed else 'unchanged'}")
