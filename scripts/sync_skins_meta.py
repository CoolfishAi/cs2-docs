"""Rebuild the selected case/collection index from one immutable CSGO-API revision."""
import json
import sys
from datetime import date
from http.client import IncompleteRead
from pathlib import Path

if __package__:
    from .update_vrs import fetch, save_snapshot
else:
    from update_vrs import fetch, save_snapshot

REVISION = "1e191425a78389f25093e10c3e74f72da95701bf"
AS_OF = "2026-11-27"
REPO = "ByMykel/CSGO-API"
BLOB = f"https://github.com/{REPO}/blob/{REVISION}"
RAW = f"https://raw.githubusercontent.com/{REPO}/{REVISION}"
OUTPUT = Path(__file__).resolve().parents[1] / "data" / "collections_index.json"

# first_sale_date is not the release date. Verify case years against the launch announcements.
CASES = {
    "crate-4018": (2014, "https://blog.counter-strike.net/2014/07/9804/"),
    "crate-4880": (2023, "https://blog.counter-strike.net/2023/02/41047/"),
    "crate-4904": (2024, "https://steamcommunity.com/games/CSGO/announcements/detail/4064004264605234736"),
    "crate-7003": (2024, "https://steamcommunity.com/games/CSGO/announcements/detail/4674264042199559951"),
}
COLLECTIONS = (
    "collection-set-cobblestone", "collection-set-norse", "collection-set-stmarc",
    "collection-set-op10-ct", "collection-set-op10-t",
    "collection-set-dust-2-2021", "collection-set-mirage-2021",
)
FILES = {
    "skins": "public/api/zh-CN/skins.json",
    "english": "public/api/en/skins.json",
    "crates": "public/api/zh-CN/crates.json",
    "collections": "public/api/zh-CN/collections.json",
}


def index_by_id(rows):
    index = {row["id"]: row for row in rows}
    if len(index) != len(rows):
        raise ValueError("Duplicate upstream item ID")
    return index


def skin_summary(skin, english_name=None):
    low, high = skin["min_float"], skin["max_float"]
    if low is None and high is None:
        if not skin["id"].startswith("skin-vanilla-"):
            raise ValueError(f"Missing wear range for {skin['id']}")
    elif not (type(low) in (float, int) and type(high) in (float, int) and 0 <= low <= high <= 1):
        raise ValueError(f"Invalid wear range for {skin['id']}: {low}, {high}")
    result = {"name": skin["name"], "min_float": low, "max_float": high}
    if english_name:
        result["name_en"] = english_name
    if skin.get("phase"):
        result["phase"] = skin["phase"]
    return result


def summarize(group, skins, english, case=False):
    weapons = [skins[item["id"]] for item in group["contains"]
               if item["rarity"]["id"] == "rarity_ancient_weapon"]
    if not weapons:
        raise ValueError(f"No covert weapon in selected group {group['id']}")
    result = {
        "id": group["id"], "name": group["name"], "kind": "case" if case else "collection",
        "covert": [skin_summary(s, english[s["id"]]["name"]) for s in weapons],
    }
    if case:
        if group["type"] != "Case" or not group["contains_rare"]:
            raise ValueError(f"Incomplete weapon case {group['id']}")
        result["name_en"] = group["market_hash_name"]
        result["release_year"], result["release_source"] = CASES[group["id"]]
        result["rare_special"] = [skin_summary(skins[item["id"]]) for item in group["contains_rare"]]
        # All covert weapons in these cases belong to the same named weapon collection.
        collections = {c["name"] for weapon in weapons for c in weapon["collections"]}
        if len(collections) != 1:
            raise ValueError(f"Ambiguous case collection: {group['id']}")
        result["collection_name"] = collections.pop()
    else:
        result["release_year"] = date.fromisoformat(group["release_date"]).year
    return result


def fetch_snapshot():
    data = {name: index_by_id(json.loads(fetch(f"{RAW}/{path}"))) for name, path in FILES.items()}
    records = [summarize(data["crates"][cid], data["skins"], data["english"], case=True) for cid in CASES]
    records.extend(summarize(data["collections"][cid], data["skins"], data["english"]) for cid in COLLECTIONS)
    return {
        "as_of": AS_OF, "source_commit": REVISION,
        "sources": {name: f"{BLOB}/{path}" for name, path in FILES.items()},
        "license_url": f"{BLOB}/LICENSE", "license_notice": fetch(f"{RAW}/LICENSE").strip(),
        "records": records,
    }


if __name__ == "__main__":
    try:
        snapshot = fetch_snapshot()
        changed = save_snapshot(snapshot, OUTPUT)
    except (OSError, IncompleteRead, ValueError, KeyError, TypeError) as error:
        sys.exit(f"Skin metadata sync failed: {error}")
    print(f"Skin metadata {AS_OF} ({REVISION[:12]}), {len(snapshot['records'])} records: "
          f"{'updated' if changed else 'unchanged'}")
