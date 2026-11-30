"""Refresh data/vrs.json from Valve's dated live standings using Python's stdlib."""

import json
import os
import re
import sys
import tempfile
import time
from datetime import date
from http.client import IncompleteRead
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen


REPO = "ValveSoftware/counter-strike_regional_standings"
REPO_URL = f"https://github.com/{REPO}"
API = f"https://api.github.com/repos/{REPO}"
RAW = f"https://raw.githubusercontent.com/{REPO}"
OUTPUT = Path(__file__).resolve().parents[1] / "data" / "vrs.json"
REGIONS = ("global", "europe", "americas", "asia")
LIMIT = 30
FILENAME = re.compile(r"standings_(global|europe|americas|asia)_(\d{4}_\d{2}_\d{2})\.md")


def fetch(url):
    headers = {"User-Agent": "cs2-docs-vrs-sync"}
    if url.startswith(API + "/") and os.getenv("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    request = Request(url, headers=headers)
    for attempt in range(4):
        try:
            with urlopen(request, timeout=30) as response:
                return response.read().decode("utf-8-sig")
        except (OSError, IncompleteRead) as error:
            if isinstance(error, HTTPError) and error.code < 500 and error.code != 429:
                raise
            if attempt == 3:
                raise
            time.sleep(2 ** attempt)


def latest_files(entries, year):
    by_date = {}
    for entry in entries:
        match = FILENAME.fullmatch(entry["name"])
        if entry["type"] == "file" and match:
            region, stamp = match.groups()
            as_of = date.fromisoformat(stamp.replace("_", "-")).isoformat()
            if as_of[:4] != year:
                raise ValueError(f"Unexpected date in live/{year}/{entry['name']}")
            by_date.setdefault(as_of, {})[region] = entry["path"]
    if not by_date:
        raise ValueError(f"No standings found in live/{year}")
    as_of = max(by_date)
    missing = set(REGIONS) - by_date[as_of].keys()
    if missing:
        raise ValueError(f"Incomplete release {as_of}, missing {', '.join(sorted(missing))}")
    return as_of, by_date[as_of]


def parse_table(markdown, region, as_of):
    title = "Standings" if region == "global" else f"Regional Standings for {region.title()}"
    expected_title = f"### {title} as of {as_of.replace('-', '_')}"
    if re.sub(r"<br\s*/?>", "", markdown.splitlines()[0]).strip() != expected_title:
        raise ValueError(f"Unexpected {region} standings heading for {as_of}")
    rows = [line.strip().strip("|").split("|") for line in markdown.splitlines()
            if line.strip().startswith("|")]
    if not rows or [cell.strip() for cell in rows[0]][:4] != [
        "Standing", "Points", "Team Name", "Roster"
    ]:
        raise ValueError(f"Unexpected {region} standings columns")

    teams = []
    count = 0
    previous_points = None
    for row in rows[2:]:
        rank, points, team, roster, *_ = [cell.strip() for cell in row]
        rank, points = int(rank), int(points)
        players = [player.strip() for player in roster.split(",")]
        if rank != count + 1 or points < 0 or not team or not all(players):
            raise ValueError(f"Invalid {region} standings row at rank {count + 1}")
        if previous_points is not None and points > previous_points:
            raise ValueError(f"Unexpected points order in {region} at rank {rank}")
        if rank <= LIMIT:
            teams.append({"rank": rank, "points": points, "team": team, "roster": players})
        count, previous_points = rank, points
    if not teams:
        raise ValueError(f"Empty {region} standings")
    return {"total": count, "teams": teams}


def fetch_snapshot():
    # Pin listings and all four raw files to one commit, including mid-run updates.
    commits = json.loads(fetch(f"{API}/commits?sha=main&path=live&per_page=1"))
    revision = commits[0]["sha"]
    if not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ValueError("Invalid upstream commit")
    folders = json.loads(fetch(f"{API}/contents/live?ref={revision}"))
    year = max(e["name"] for e in folders if e["type"] == "dir" and re.fullmatch(r"\d{4}", e["name"]))
    entries = json.loads(fetch(f"{API}/contents/live/{year}?ref={revision}"))
    as_of, files = latest_files(entries, year)
    standings = {}
    for region in REGIONS:
        path = files[region]
        table = parse_table(fetch(f"{RAW}/{revision}/{path}"), region, as_of)
        standings[region] = {"source_url": f"{REPO_URL}/blob/{revision}/{path}", **table}
    return {"as_of": as_of, "source_repo": REPO_URL, "source_commit": revision,
            "limit": LIMIT, "standings": standings}


def save_snapshot(snapshot, output):
    if output.exists():
        previous = json.loads(output.read_text(encoding="utf-8"))
        if previous["as_of"] > snapshot["as_of"]:
            raise ValueError(f"Upstream date precedes saved snapshot {previous['as_of']}")
        if previous == snapshot:
            return False
    payload = json.dumps(snapshot, indent=2, ensure_ascii=False) + "\n"
    with tempfile.NamedTemporaryFile(dir=output.parent, delete=False) as staging:
        temp_path = Path(staging.name)
    try:
        temp_path.write_text(payload, encoding="utf-8", newline="\n")
        os.replace(temp_path, output)
    finally:
        temp_path.unlink(missing_ok=True)
    return True


if __name__ == "__main__":
    try:
        snapshot = fetch_snapshot()
        changed = save_snapshot(snapshot, OUTPUT)
    except (OSError, ValueError, IndexError, KeyError, IncompleteRead) as error:
        sys.exit(f"VRS update failed: {error}")
    print(f"VRS {snapshot['as_of']} ({snapshot['source_commit'][:12]}): "
          f"{'updated' if changed else 'unchanged'}")
