"""Offline Steam News fixtures exercise the same refresh path as the scheduled job."""
import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from scripts import fetch_patch_notes as patches


def release(gid="101", timestamp=1735776000, **extra):
    return {"gid": gid, "title": "Counter-Strike 2 Update", "appid": 730, "date": timestamp,
            "feedname": patches.FEED, "tags": ["patchnotes"],
            "url": f"https://steamstore-a.akamaihd.net/news/externalpost/{patches.FEED}/{gid}",
            "contents": r"[p]\[ MAPS ][/p][list][*]Fixed A &amp; B.[/*][/list]", **extra}


def feed(*items):
    return {"appnews": {"appid": 730, "newsitems": list(items)}}


class PatchNotesTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.output = Path(directory.name, "patch_notes.json")

    def refresh(self, payload):
        with patch.object(patches, "urlopen", return_value=io.BytesIO(json.dumps(payload).encode())):
            return patches.refresh(self.output)

    def test_dedupe_filter_sort_and_repeat(self):
        latest = release()
        self.assertTrue(self.refresh(feed(release("99", 1735603200), latest, latest,
                                          release(tags=["news"]), release(feedname="external"),
                                          release(appid=731))))
        snapshot = json.loads(self.output.read_text("utf-8"))
        self.assertEqual([r["gid"] for r in snapshot["notes"]], ["101", "99"])
        self.assertEqual(snapshot["as_of"], "2025-01-02")
        self.assertEqual(snapshot["notes"][0]["content_excerpt"], "[ MAPS ] Fixed A & B.")
        self.assertFalse(self.refresh(feed(latest)))
        edited = release(contents="[p]Updated the description[/p]")
        self.assertTrue(self.refresh(feed(edited)))
        self.assertEqual(len(json.loads(self.output.read_text("utf-8"))["notes"]), 2)

    def test_bad_responses_leave_snapshot_unchanged(self):
        self.refresh(feed(release()))
        original = self.output.read_bytes()
        for payload in (feed(), feed(release("99", 1735603200)), feed(release(url="https://example.org")),
                        feed(release(), release(contents="conflicting duplicate")), {"appnews": {}}):
            with self.subTest(payload=payload), self.assertRaises((ValueError, KeyError)):
                self.refresh(payload)
            self.assertEqual(self.output.read_bytes(), original)
        with patch.object(patches, "urlopen", side_effect=OSError("offline")), self.assertRaises(OSError):
            patches.refresh(self.output)
        self.assertEqual(self.output.read_bytes(), original)

    def test_only_most_recent_notes_are_saved(self):
        self.refresh(feed(*(release(str(i), 1735776000 + i) for i in range(1, patches.LIMIT + 2))))
        saved = json.loads(self.output.read_text("utf-8"))["notes"]
        self.assertEqual(len(saved), patches.LIMIT)
        self.assertEqual(saved[-1]["gid"], "2")

    def test_patch_topics_flag_pages_that_need_review(self):
        item = release(contents="[p]MAPS and weapon reload changes plus VAC input automation.[/p]")
        parsed = patches.parse_feed(feed(item))
        self.assertEqual(parsed["101"]["impact_topics"], ["map", "weapons", "anti-cheat"])

    def test_patch_without_known_topic_is_still_kept(self):
        item = release(contents="[p]Fixed a localization typo.[/p]")
        parsed = patches.parse_feed(feed(item))
        self.assertEqual(parsed["101"]["impact_topics"], [])
