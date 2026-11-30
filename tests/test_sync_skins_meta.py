import json

import pytest

from scripts import sync_skins_meta as sync


def fixture_files():
    covert_id = "skin-inheritance"
    vanilla_id = "skin-vanilla-knife"
    gun = {"id": covert_id, "name": "AK-47 | 传承", "min_float": 0, "max_float": 0.797346,
           "collections": [{"name": "千瓦收藏品"}], "image": "discard.png"}
    knife = {"id": vanilla_id, "name": "廓尔喀刀（★）", "min_float": None, "max_float": None}
    content = [{"id": "blue", "rarity": {"id": "rarity_rare_weapon"}},
               {"id": covert_id, "rarity": {"id": "rarity_ancient_weapon"}}]
    case = {"id": "crate-4904", "name": "千瓦武器箱", "market_hash_name": "Kilowatt Case",
            "type": "Case", "first_sale_date": "1999-01-01", "contains": content,
            "contains_rare": [{"id": vanilla_id, "rarity": {"id": "rarity_ancient_weapon"}}]}
    collection = {"id": "collection-k", "name": "千瓦收藏品", "release_date": "2024-02-07",
                  "contains": content}
    return {"skins": [gun, knife], "english": [{"id": covert_id, "name": "AK-47 | Inheritance"}],
            "crates": [case], "collections": [collection]}


def test_snapshot_is_pinned_and_repeatable(tmp_path, monkeypatch):
    files = fixture_files()
    monkeypatch.setattr(sync, "CASES", {"crate-4904": sync.CASES["crate-4904"]})
    monkeypatch.setattr(sync, "COLLECTIONS", ["collection-k"])
    responses = {f"{sync.RAW}/{path}": json.dumps(files[key]) for key, path in sync.FILES.items()}
    responses[f"{sync.RAW}/LICENSE"] = "MIT License\n..."
    monkeypatch.setattr(sync, "fetch", responses.__getitem__)

    snapshot = sync.fetch_snapshot()
    case, collection = snapshot["records"]
    assert case["release_year"] == collection["release_year"] == 2024
    assert case["collection_name"] == collection["name"]
    assert len(case["covert"]) == 1
    assert case["covert"] == collection["covert"] == [
        {"name": "AK-47 | 传承", "name_en": "AK-47 | Inheritance", "min_float": 0, "max_float": 0.797346}
    ]
    assert case["rare_special"] == [{"name": "廓尔喀刀（★）", "min_float": None, "max_float": None}]
    assert "rare_special" not in collection
    assert "discard.png" not in json.dumps(snapshot)
    assert all(snapshot["source_commit"] in url for url in snapshot["sources"].values())

    output = tmp_path / "snapshot.json"
    assert sync.save_snapshot(snapshot, output)
    unchanged = output.read_bytes()
    assert not sync.save_snapshot(sync.fetch_snapshot(), output)
    assert output.read_bytes() == unchanged

    del responses[f"{sync.RAW}/{sync.FILES['collections']}"]
    with pytest.raises(KeyError):
        sync.save_snapshot(sync.fetch_snapshot(), output)
    assert output.read_bytes() == unchanged


@pytest.mark.parametrize("lo,hi", [(None, 0.8), (None, None), (0.7, 0.2), (0, 1.5), (False, 0.5)])
def test_invalid_painted_wear_caps(lo, hi):
    with pytest.raises(ValueError, match="wear range"):
        sync.skin_summary({"id": "painted", "name": "finish", "min_float": lo, "max_float": hi})


def test_snapshot_rejects_duplicate_ids_and_missing_joins():
    with pytest.raises(ValueError, match="Duplicate"):
        sync.index_by_id([{"id": "same"}, {"id": "same"}])
    files = fixture_files()
    with pytest.raises(KeyError):
        sync.summarize(files["crates"][0], {}, {}, case=True)
    files["crates"][0]["contains_rare"] = []
    with pytest.raises(ValueError, match="Incomplete weapon case"):
        sync.summarize(files["crates"][0], sync.index_by_id(files["skins"]),
                       sync.index_by_id(files["english"]), case=True)


def test_checked_in_index_preserves_license_and_selection():
    data = json.loads(sync.OUTPUT.read_text(encoding="utf-8"))
    assert data["source_commit"] == sync.REVISION and data["as_of"] == sync.AS_OF
    assert "Copyright (c) 2023 ByMykel" in data["license_notice"]
    assert set(sync.index_by_id(data["records"])) == set(sync.CASES) | set(sync.COLLECTIONS)
    assert all(r["covert"] for r in data["records"])
    assert all(r["rare_special"] for r in data["records"] if r["kind"] == "case")
