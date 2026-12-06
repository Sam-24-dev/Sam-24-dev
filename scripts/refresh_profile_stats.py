"""Refresh Signal Desk's public GitHub snapshots as one validated change."""

import argparse
import hashlib
import json
import os
import re
import stat
import sys
import tempfile
import xml.etree.ElementTree as ET
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta, timezone
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, build_opener, HTTPRedirectHandler


REPOS = (
    "chicago-energy-benchmarking-analysis", "RideFare-ETL-Pipeline",
    "Technology-trend-analysis-platform", "ecuador-prioritizer",
    "Logis-Gates-Challenge-Game", "customer-profile-analytics-powerbi",
)
CALENDAR = "https://github.com/users/Sam-24-dev/contributions"
ACCOUNT = "https://api.github.com/users/Sam-24-dev"
LANGUAGES = {repo: f"https://api.github.com/repos/Sam-24-dev/{repo}/languages" for repo in REPOS}
OUTPUT_BRANCH = "https://raw.githubusercontent.com/Sam-24-dev/Sam-24-dev/output"
GYE = timezone(timedelta(hours=-5), "Guayaquil")
README = Path("README.md")
ASSETS = Path("assets/profile")
ACTIVITY = ASSETS / "github-activity-snapshot.svg"
MIX = ASSETS / "github-languages-snapshot.svg"
STATIC = ASSETS / "github-snake-static.svg"
OUTPUTS = (README, ACTIVITY, MIX, STATIC)
START = "<!-- SIGNAL-DESK-STATS:START -->"
END = "<!-- SIGNAL-DESK-STATS:END -->"
SVG = "{http://www.w3.org/2000/svg}"
MAX_BYTES = 2_000_000


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def get(url):
    """Fetch only the reviewed public endpoints; never send Git credentials."""
    if url not in (CALENDAR, ACCOUNT, *LANGUAGES.values()):
        raise ValueError("Unexpected public source")
    headers = {"User-Agent": "SignalDeskProfileStats/1.0", "Accept-Language": "en-US"}
    if url != CALENDAR:
        headers.update(Accept="application/vnd.github+json")
    with build_opener(NoRedirect).open(Request(url, headers=headers), timeout=20) as response:
        body = response.read(MAX_BYTES + 1)
        if response.status != 200 or not 0 < len(body) <= MAX_BYTES:
            raise ValueError("Unexpected response status or size")
        return body


class ContributionCalendar(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.cells = {}
        self.tooltips = {}
        self.tooltip = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "td" and {"data-date", "data-level", "id"} <= attrs.keys():
            day = date.fromisoformat(attrs["data-date"])
            if day in self.cells:
                raise ValueError("Duplicate calendar day")
            self.cells[day] = (attrs["id"], int(attrs["data-level"]))
        if tag == "tool-tip" and attrs.get("for", "").startswith("contribution-day-component-"):
            self.tooltip = attrs["for"]
            if self.tooltip in self.tooltips:
                raise ValueError("Duplicate calendar tooltip")
            self.tooltips[self.tooltip] = []

    def handle_data(self, data):
        if self.tooltip is not None:
            self.tooltips[self.tooltip].append(data)

    def handle_endtag(self, tag):
        if tag == "tool-tip":
            self.tooltip = None


def calendar_window(raw, cutoff):
    graph = ContributionCalendar()
    graph.feed(raw.decode("utf-8"))
    graph.close()
    days = [cutoff - timedelta(days=363 - day) for day in range(364)]
    data = []
    ids = set()
    for day in days:
        if day not in graph.cells:
            raise ValueError(f"Missing public calendar date {day}")
        cell_id, level = graph.cells[day]
        if cell_id in ids or cell_id not in graph.tooltips or level not in range(5):
            raise ValueError(f"Invalid calendar cell for {day}")
        ids.add(cell_id)
        label = " ".join("".join(graph.tooltips[cell_id]).split())
        match = re.fullmatch(r"(No|[0-9]+(?:,[0-9]{3})*) contributions? on .+", label, re.I)
        if not match:
            raise ValueError(f"Unrecognized calendar tooltip for {day}")
        count = 0 if match[1].lower() == "no" else int(match[1].replace(",", ""))
        if bool(count) != bool(level):
            raise ValueError(f"Calendar count and level disagree for {day}")
        data.append((count, level))
    return days, data


def activity_stats(data):
    counts = [n for n, _ in data]
    streak = longest = 0
    for n in counts:
        streak = streak + 1 if n else 0
        longest = max(longest, streak)
    recent = counts[-84:]
    return {
        "contributions": sum(counts),
        "active_days": sum(n > 0 for n in counts),
        "end_streak_days": streak,
        "longest_streak_days": longest,
        "last_12_7day_totals": [sum(recent[i:i + 7]) for i in range(0, 84, 7)],
    }


def language_stats(per_repo):
    totals = Counter()
    for repo in REPOS:
        mix = per_repo[repo]
        if (not isinstance(mix, dict) or not mix
                or any(not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9 .+#_()/-]{0,39}", key)
                       or key == "Other" or type(value) is not int or value <= 0
                       for key, value in mix.items())):
            raise ValueError(f"Missing or invalid language bytes for {repo}")
        totals.update(mix)
    total = totals.total()
    ranked = sorted(totals.items(), key=lambda pair: (-pair[1], pair[0]))[:5]
    rest = total - sum(n for _, n in ranked)
    if rest:
        ranked.append(("Other", rest))
    return total, [(lang, n, f"{n / total:.1%}") for lang, n in ranked]


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def svg(w, h, title, desc, body, meta):
    encoded = escape(json.dumps(meta, sort_keys=True, separators=(",", ":")))
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">'
        f'<title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>'
        f'<metadata>{encoded}</metadata>{body}</svg>\n'
    )


def label(x, y, value, color="#e9f5ff", size=22, weight=550, extra=""):
    return (
        f'<text x="{x}" y="{y}" fill="{color}" font-family="Segoe UI,Arial,sans-serif" '
        f'font-size="{size}" font-weight="{weight}" {extra}>{escape(str(value))}</text>'
    )


def rect(x, y, w, h, radius, color, stroke=None):
    border = f' stroke="{stroke}"' if stroke else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{color}"{border}/>'


def panel(w, h):
    return rect(.5, .5, w - 1, h - 1, 15, "#0b182b", "#354b68")


def date_label(day):
    return f"{day:%d %b %Y}"


def render_activity(stats, days, observed_utc, fingerprint):
    """Retain the approved four-card and twelve-bar SVG composition."""
    end = days[-1]
    body = panel(586, 359) + rect(22, 23, 5, 24, 2, "#63e7eb")
    body += label(36, 42, "GITHUB ACTIVITY", "#7ff2ee", 24, 720, 'letter-spacing="1.2"')
    body += label(562, 42, "SNAPSHOT", "#c0abff", 17, 700, 'text-anchor="end"')
    tiles = (
        (f"{stats['contributions']:,}", "Contributions", "#65eee9"),
        (str(stats["public_repositories"]), "Public repos", "#8dc1ff"),
        (f"{stats['end_streak_days']}d", "End streak", "#cfbbff"),
        (f"{stats['longest_streak_days']}d", "Longest", "#edbeff"),
    )
    for i, (value, heading, accent) in enumerate(tiles):
        x = 21 + i * 142
        body += rect(x, 66, 119, 77, 9, "#142843", "#304d69")
        body += label(x + 11, 107, value, accent, 33, 730)
        body += label(x + 11, 131, heading, "#c1d3e8", 16)
    body += label(22, 183, "LAST 12 WEEKS", "#deedff", 22, 700)
    body += label(562, 183, "7-day totals", "#b6c7da", 19, 550, 'text-anchor="end"')
    for y in (211, 252, 293):
        body += f'<path d="M27 {y}H559" stroke="#2c4865" stroke-width="1" stroke-dasharray="4 5"/>'
    highs = max(stats["last_12_7day_totals"]) or 1
    for i, count in enumerate(stats["last_12_7day_totals"]):
        height = round(count * 81 / highs)
        x = 32 + i * 44
        if height:
            body += rect(x, 293 - height, 27, height, 3, "#bda7ff" if i == 11 else "#51cfd6")
        body += label(x + 13, max(208, 287 - height), count, "#e3efff", 15, 670, 'text-anchor="middle"')
    body += label(25, 327, days[-84].strftime("%b %d"), "#b2c7dd", 17)
    body += label(563, 327, end.strftime("%b %d"), "#b2c7dd", 17, 550, 'text-anchor="end"')
    body += label(25, 349, f"Calendar window through {date_label(end)} · UTC", "#b2c7dd", 16)
    alt = (
        f"{tiles[0][0]} contributions, {tiles[1][0]} public repositories; "
        f"{stats['end_streak_days']}-day ending streak, "
        f"{stats['longest_streak_days']}-day longest streak. "
        f"Calendar through {date_label(end)} UTC."
    )
    desc = alt + " Weekly totals, oldest first: " + ", ".join(map(str, stats["last_12_7day_totals"])) + "."
    meta = {
        **stats, "sources": {"calendar": CALENDAR, "account": ACCOUNT},
        "cell_range": [days[0].isoformat(), end.isoformat()], "retrieved_utc": observed_utc,
        "inputs_sha256": fingerprint,
    }
    return svg(586, 359, "GitHub activity snapshot", desc, body, meta), alt


def render_languages(per_repo, observed_utc, observed_date):
    total, ranked = language_stats(per_repo)
    height = 113 + len(ranked) * 37
    body = panel(586, height) + rect(22, 22, 5, 24, 2, "#bf9aff")
    body += label(36, 42, "MOST USED LANGUAGES", "#d3bcff", 24, 720, 'letter-spacing=".8"')
    body += label(562, 42, "BYTE SHARE", "#85edea", 16, 720, 'text-anchor="end"')
    colors = ("#61eff0", "#a4b7ff", "#d6a8ff", "#82c3fb", "#8aeabe", "#777fa9")
    for i, (lang, count, share) in enumerate(ranked):
        y = 77 + i * 37
        body += label(25, y, lang, size=20, weight=620, extra='textLength="180" lengthAdjust="spacingAndGlyphs"' if len(lang) > 18 else "")
        body += rect(219, y - 16, 230, 10, 4, "#25405b")
        body += rect(219, y - 16, max(1, round(230 * count / total)), 10, 4, colors[i])
        body += label(561, y, share, size=20, weight=690, extra='text-anchor="end"')
    body += label(25, height - 15, f"Six repositories · GitHub language bytes · {date_label(observed_date)}", "#b6cce2", 17)
    alt = ", ".join(f"{lang} {share}" for lang, _, share in ranked) + ". Byte shares, not proficiency."
    meta = {
        "sources": LANGUAGES, "retrieved_utc": observed_utc, "per_repository_bytes": per_repo,
        "total_bytes": total, "shares": {lang: share for lang, _, share in ranked},
    }
    return svg(586, height, "Language distribution by bytes in six featured repositories", alt, body, meta), alt


def render_static(days, data, observed_utc):
    w, h = 586, 145
    end = days[-1]
    body = panel(w, h) + label(23, 34, "CONTRIBUTION CALENDAR · STATIC VIEW", "#a8f7f6", 21, 720)
    body += label(23, 130, f"GitHub calendar · through {date_label(end)} UTC", "#bbcee3", 16)
    colors = ("#162a41", "#20506e", "#267e8e", "#3ebbb8", "#69f1d9")
    for i, (_, level) in enumerate(data):
        col, row = divmod(i, 7)
        body += rect(round(22 + 10.35 * col, 2), round(46 + 10.1 * row, 2), 8, 8, 1.6, colors[level])
    meta = {
        "source": CALENDAR, "cell_range": [days[0].isoformat(), end.isoformat()],
        "retrieved_utc": observed_utc, "weeks": 52,
        "level_0_to_4": "".join(str(level) for _, level in data),
    }
    desc = f"Reduced-motion view. Colors show the 364 daily activity levels through {date_label(end)} UTC."
    return svg(w, h, "Static GitHub contribution calendar", desc, body, meta)


def metadata(image):
    info = parse_svg(image).find(f"{SVG}metadata")
    if info is None or not info.text:
        raise ValueError("Missing snapshot metadata")
    return json.loads(info.text)


def readme_block(days, activity_alt, language_alt, observed):
    end = days[-1]
    local = observed.astimezone(GYE)
    return f"""
<a href="https://github.com/Sam-24-dev?tab=overview"><img src="./{ACTIVITY.as_posix()}" width="586" alt="{escape(activity_alt)}" /></a>

<img src="./{MIX.as_posix()}" width="586" alt="{escape(language_alt)}" />

**Calendar:** {date_label(days[0])} – {date_label(end)} (UTC, inclusive). **Collected:** {date_label(local)} {local:%H:%M} Guayaquil / {date_label(observed)} {observed:%H:%M} UTC. GitHub may revise past dates. [Sources and methodology](./docs/profile-stats.md)

### Contribution Snake

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./{STATIC.as_posix()}" />
  <source media="(prefers-color-scheme: dark)" srcset="{OUTPUT_BRANCH}/github-contribution-grid-snake-dark.svg" />
  <img src="{OUTPUT_BRANCH}/github-contribution-grid-snake.svg" width="880" alt="Contribution Snake over the GitHub calendar. Reduced-motion view: static calendar through {date_label(end)} UTC." loading="lazy" />
</picture>

[View the static calendar](./{STATIC.as_posix()})
"""


def replace_block(readme, block):
    if readme.count(START) != 1 or readme.count(END) != 1:
        raise ValueError("Expected exactly one pair of Signal Desk markers")
    pattern = re.compile(rf"^{re.escape(START)}\n.*?^{re.escape(END)}$", re.M | re.S)
    match = pattern.search(readme)
    if match is None or "PORTFOLIO-QUALITY:" in match[0]:
        raise ValueError("Malformed or overlapping Signal Desk markers")
    return readme[:match.start()] + START + "\n" + block + "\n" + END + readme[match.end():]


def safe_path(root, rel):
    path = root / rel
    for current in (path, *path.parents):
        if current == root:
            break
        mode = current.lstat()
        if (stat.S_ISLNK(mode.st_mode)
                or getattr(mode, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT):
            raise ValueError(f"Refusing symlink or reparse point: {rel}")
    if not path.is_file():
        raise ValueError(f"Missing or non-regular profile file: {rel}")
    return path


def parse_svg(image):
    # The UTF-8 SVGs are local or generated. Reject all XML declarations/DTD/entity syntax before parsing.
    if "<!" in image:
        raise ValueError("DOCTYPE and entity declarations are not accepted")
    return ET.fromstring(image)  # nosec B314


def validate_svg(image):
    root = parse_svg(image)
    allowed = {"svg", "title", "desc", "metadata", "rect", "path", "text"}
    for element in root.iter():
        if (not element.tag.startswith(SVG) or element.tag.removeprefix(SVG) not in allowed
                or any(key.startswith("on") or key in {"href", "style"} or "}" in key
                       or "url(" in value.lower() for key, value in element.attrib.items())):
            raise ValueError("Unexpected active or external SVG content")
    metadata(image)


def generate(paths, payload, cutoff, now):
    days, data = calendar_window(payload["calendar"], cutoff)
    user = json.loads(payload["account"])
    if (user.get("login") != "Sam-24-dev" or type(user.get("public_repos")) is not int
            or user["public_repos"] < 0):
        raise ValueError("Invalid public repository count")
    per_repo = {repo: json.loads(payload[repo]) for repo in REPOS}
    stats = {**activity_stats(data), "public_repositories": user["public_repos"]}
    fingerprint = digest([cutoff.isoformat(), data, stats["public_repositories"], per_repo])
    previous = metadata(paths[ACTIVITY])
    observed = now.replace(microsecond=0)
    if previous.get("inputs_sha256") == fingerprint:
        observed = datetime.fromisoformat(previous["retrieved_utc"])
        if observed.utcoffset() != timedelta(0) or not cutoff < observed.date() <= now.date():
            raise ValueError("Invalid timestamp in existing snapshot")
    stamp = observed.isoformat()
    activity, activity_alt = render_activity(stats, days, stamp, fingerprint)
    mix, mix_alt = render_languages(per_repo, stamp, observed.astimezone(GYE).date())
    static = render_static(days, data, stamp)
    for image in (activity, mix, static):
        validate_svg(image)
    block = readme_block(days, activity_alt, mix_alt, observed)
    # Preserve Windows line endings, if the checkout has them, outside the generated block.
    readme = paths[README]
    updated = replace_block(readme.replace("\r\n", "\n"), block)
    if "\r\n" in readme:
        if "\n" in readme.replace("\r\n", ""):
            raise ValueError("Mixed README line endings")
        updated = updated.replace("\n", "\r\n")
    return {README: updated, ACTIVITY: activity, MIX: mix, STATIC: static}


def refresh(root, cutoff, now, *, write=False, fetch=get):
    if not now.tzinfo or now.utcoffset() != timedelta(0) or cutoff >= now.date():
        raise ValueError("Cutoff must be a completed UTC date")
    root = root.resolve()
    files = {rel: safe_path(root, rel) for rel in OUTPUTS}
    original = {rel: path.read_bytes().decode("utf-8") for rel, path in files.items()}
    replace_block(original[README].replace("\r\n", "\n"), "")
    urls = {"calendar": CALENDAR, "account": ACCOUNT, **LANGUAGES}
    with ThreadPoolExecutor(max_workers=4) as executor:
        payload = dict(zip(urls, executor.map(fetch, urls.values()), strict=True))
    updated = generate(original, payload, cutoff, now)
    changed = tuple(rel for rel in OUTPUTS if original[rel] != updated[rel])
    if write and changed:
        # Move only validated outputs. The workflow commits them together or publishes none.
        with tempfile.TemporaryDirectory(prefix=".profile-stats-", dir=root) as temp:
            for i, rel in enumerate(changed):
                (Path(temp) / str(i)).write_bytes(updated[rel].encode("utf-8"))
            if any(path.read_bytes() != original[rel].encode("utf-8") for rel, path in files.items()):
                raise ValueError("Profile files changed during generation; try again")
            for i, rel in enumerate(changed):
                os.replace(Path(temp) / str(i), files[rel])
    return changed, metadata(updated[ACTIVITY])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Apply the validated outputs; default is read-only")
    parser.add_argument("--cutoff", type=date.fromisoformat, help="Most recent included UTC day (default: yesterday)")
    args = parser.parse_args()
    now = datetime.now(timezone.utc)
    cutoff = args.cutoff or now.date() - timedelta(days=1)
    try:
        changed, result = refresh(Path(__file__).resolve().parents[1], cutoff, now, write=args.write)
    except (OSError, ValueError, TypeError, KeyError, AttributeError, ET.ParseError) as error:
        print(f"Stats refresh aborted: {error}", file=sys.stderr)
        return 1
    print(json.dumps({"write": args.write, "changed": [p.as_posix() for p in changed], "activity": result}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
