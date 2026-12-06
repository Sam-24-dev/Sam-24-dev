import json
import sys
import tempfile
import unittest
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import refresh_profile_stats as stats


CUTOFF = date(2026, 12, 5)
NOW = datetime(2026, 12, 6, 3, 27, tzinfo=timezone.utc)


def page(counts):
    cells = []
    for i, count in enumerate(counts):
        day = CUTOFF - timedelta(days=363 - i)
        cell = f"contribution-day-component-{i}"
        text = f"{count:,}" if count else "No"
        cells.append(
            f'<td id="{cell}" data-level="{2 if count else 0}" data-date="{day}"></td>'
            f'<tool-tip for="{cell}">{text} contributions on {day}.</tool-tip>'
        )
    return "".join(cells).encode()


class ProfileStatsTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        (self.root / stats.ASSETS).mkdir(parents=True)
        self.legacy = "<!-- PORTFOLIO-QUALITY:START -->\nlegacy payload\n<!-- PORTFOLIO-QUALITY:END -->\n"
        (self.root / stats.README).write_bytes(f"# Demo\n\n{stats.START}\n{stats.END}\n\n{self.legacy}".encode())
        old = stats.svg(1, 1, "Old", "Old", "", {"retrieved_utc": "2026-12-01T08:00:00+00:00"})
        for path in stats.OUTPUTS[1:]:
            (self.root / path).write_bytes(old.encode())
        (self.root / stats.ASSETS / "wakatime-snapshot.svg").write_bytes(b"Historical WakaTime snapshot")
        calendar = page([0] * 355 + [1, 2, 3, 4, 0, 0, 1000, 7, 8])
        mix = {"Python": 55, "JSON": 25, "HTML": 10, "CSS": 6, "R": 3, "Shell": 1}
        self.responses = {url: json.dumps(mix).encode() for url in stats.LANGUAGES.values()}
        self.responses[stats.CALENDAR] = calendar
        self.responses[stats.ACCOUNT] = b'{"login":"Sam-24-dev", "public_repos":25}'

    def refresh(self, **kwargs):
        return stats.refresh(self.root, CUTOFF, kwargs.pop("now", NOW),
                             fetch=kwargs.pop("fetch", self.responses.__getitem__), **kwargs)

    def files(self):
        return {p.relative_to(self.root): p.read_bytes() for p in self.root.rglob("*") if p.is_file()}

    def test_totals_streaks_period_and_scope(self):
        before = self.files()
        changed, result = self.refresh(write=True)
        after = self.files()
        self.assertEqual(result["cell_range"], ["2025-12-07", "2026-12-05"])
        self.assertEqual(result["contributions"], 1025)
        self.assertEqual(result["active_days"], 7)
        self.assertEqual(result["public_repositories"], 25)
        self.assertEqual((result["end_streak_days"], result["longest_streak_days"]), (3, 4))
        self.assertEqual(result["last_12_7day_totals"], [0] * 10 + [3, 1022])
        self.assertEqual(set(before), set(after))
        self.assertEqual({path for path in after if before[path] != after[path]}, set(stats.OUTPUTS))
        self.assertEqual(set(changed), set(stats.OUTPUTS))
        self.assertEqual(stats.replace_block(before[stats.README].decode(), ""),
                         stats.replace_block(after[stats.README].decode(), ""))
        readme = after[stats.README].decode()
        self.assertIn("05 Dec 2026 22:27 Guayaquil / 06 Dec 2026 03:27 UTC", readme)
        self.assertIn("1,025 contributions, 25 public repositories; 3-day ending streak, 4-day longest streak", readme)
        self.assertIn("Python 55.0%, JSON 25.0%, HTML 10.0%, CSS 6.0%, R 3.0%, Other 1.0%", readme)
        self.assertLess(readme.index("prefers-reduced-motion"), readme.index("prefers-color-scheme"))
        self.assertNotIn("<details>", readme)
        for path in stats.OUTPUTS[1:]:
            image = after[path].decode()
            stats.validate_svg(image)
            self.assertEqual(stats.metadata(image)["retrieved_utc"], NOW.isoformat())
        mix = stats.metadata(after[stats.MIX].decode())
        self.assertEqual(mix["total_bytes"], 600)
        self.assertEqual(mix["shares"]["Python"], "55.0%")
        static = stats.metadata(after[stats.STATIC].decode())
        self.assertEqual(static["cell_range"], result["cell_range"])
        self.assertEqual(len(static["level_0_to_4"]), 364)

    def test_idempotent_with_same_inputs_and_cutoff(self):
        self.refresh(write=True)
        before = self.files()
        self.assertEqual(self.refresh(write=True, now=NOW + timedelta(minutes=30))[0], ())
        self.assertEqual(self.files(), before)

    def test_read_only_and_windows_line_endings(self):
        original = self.files()[stats.README].replace(b"\n", b"\r\n")
        (self.root / stats.README).write_bytes(original)
        self.assertEqual(set(self.refresh()[0]), set(stats.OUTPUTS))
        self.assertEqual((self.root / stats.README).read_bytes(), original)
        self.refresh(write=True)
        self.assertIn(self.legacy.encode().replace(b"\n", b"\r\n"), self.files()[stats.README])

    def test_verified_zero_is_not_a_missing_value(self):
        self.responses[stats.CALENDAR] = page([0] * 364)
        self.responses[stats.ACCOUNT] = b'{"login":"Sam-24-dev", "public_repos":0}'
        _, result = self.refresh(write=True)
        self.assertEqual(result["contributions"], 0)
        self.assertEqual(result["end_streak_days"], 0)
        self.assertEqual(result["longest_streak_days"], 0)
        self.assertEqual(result["last_12_7day_totals"], [0] * 12)

    def test_missing_calendar_date_keeps_all_previous_files(self):
        self.responses[stats.CALENDAR] = page([1] * 363)
        before = self.files()
        with self.assertRaisesRegex(ValueError, "Missing public calendar date"):
            self.refresh(write=True)
        self.assertEqual(self.files(), before)

    def test_missing_and_invalid_repository_language_data_keep_previous_files(self):
        before = self.files()
        for data in (b"{}", b'{"Python":true}', b'{"<script>":1}', b"not json"):
            with self.subTest(data=data):
                self.responses[stats.LANGUAGES[stats.REPOS[0]]] = data
                with self.assertRaises(ValueError):
                    self.refresh(write=True)
                self.assertEqual(self.files(), before)

    def test_network_errors_and_limits_keep_all_previous_files(self):
        before = self.files()
        for error in (URLError("network unavailable"), TimeoutError("read timed out"),
                      HTTPError(stats.ACCOUNT, 403, "rate limit exceeded", None, None),
                      HTTPError(stats.ACCOUNT, 429, "too many requests", None, None)):
            with self.subTest(error=error):
                def fetch(url):
                    if url == stats.ACCOUNT:
                        raise error
                    return self.responses[url]

                with self.assertRaises(type(error)):
                    self.refresh(write=True, fetch=fetch)
                self.assertEqual(self.files(), before)

    def test_invalid_cutoff_fails_before_fetching(self):
        with self.assertRaisesRegex(ValueError, "completed UTC date"):
            stats.refresh(self.root, NOW.date(), NOW, write=True, fetch=lambda _: self.fail("fetch called"))
        with self.assertRaisesRegex(ValueError, "completed UTC date"):
            self.refresh(now=NOW.astimezone(stats.GYE), fetch=lambda _: self.fail("fetch called"))

    def test_marker_overlap_and_invalid_markup(self):
        with self.assertRaisesRegex(ValueError, "overlapping"):
            stats.replace_block(f"{stats.START}\n{self.legacy}{stats.END}", "")
        for content in ("<script />", '<text onclick="x" />', '<rect fill="url(https://example.com)" />'):
            with self.assertRaises(ValueError):
                stats.validate_svg(stats.svg(1, 1, "T", "d", content, {}))


if __name__ == "__main__":
    unittest.main()
