import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from scripts import update_vrs as vrs


def entries(stamp, regions):
    files = []
    for region in regions:
        name = f"standings_{region}_{stamp}.md"
        files.append({"type": "file", "name": name, "path": f"live/2026/{name}"})
    return files


class StandingsTests(unittest.TestCase):
    def test_incomplete_newest_release_is_not_mixed_with_old_regions(self):
        files = entries("2026_10_05", vrs.REGIONS) + entries("2026_11_02", ["global"])
        with self.assertRaisesRegex(ValueError, "Incomplete release 2026-11-02"):
            vrs.latest_files(files, "2026")
        files.extend(entries("2026_11_02", vrs.REGIONS[1:]))
        as_of, paths = vrs.latest_files(files, "2026")
        self.assertEqual(as_of, "2026-11-02")
        self.assertTrue(all("2026_11_02" in p for p in paths.values()))

    def test_table_checks_date_region_and_ranks_beyond_retained_rows(self):
        header = ("### Regional Standings for Asia as of 2026_11_02<br />\n"
                  "| Standing | Points | Team Name | Roster | |\n"
                  "| :- | -: | :- | :- | :- |\n")
        rows = [f"| {i} | {100 - i} | Team {i} | A, B, C | [details](example.md) |"
                for i in range(1, vrs.LIMIT + 2)]
        table = header + "\n".join(rows)
        result = vrs.parse_table(table, "asia", "2026-11-02")
        self.assertEqual(result["total"], vrs.LIMIT + 1)
        self.assertEqual(len(result["teams"]), vrs.LIMIT)
        self.assertEqual(result["teams"][0], {"rank": 1, "points": 99, "team": "Team 1",
                                             "roster": ["A", "B", "C"]})
        with self.assertRaises(ValueError):
            vrs.parse_table(table, "asia", "2026-10-05")
        with self.assertRaises(ValueError):
            vrs.parse_table(table, "europe", "2026-11-02")
        with self.assertRaises(ValueError):
            vrs.parse_table(table + "\n" + rows[-1], "asia", "2026-11-02")

    def test_older_snapshot_preserves_file_and_repeat_update_is_idempotent(self):
        with TemporaryDirectory() as temp_dir:
            output = Path(temp_dir) / "vrs.json"
            current = {"as_of": "2026-11-02", "standings": {}}
            self.assertTrue(vrs.save_snapshot(current, output))
            self.assertFalse(vrs.save_snapshot(current, output))
            with self.assertRaises(ValueError):
                vrs.save_snapshot({"as_of": "2026-10-05"}, output)
            self.assertEqual(json.loads(output.read_text(encoding="utf-8")), current)
