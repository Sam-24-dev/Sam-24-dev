# Signal Desk statistics

The README cards are dated snapshots, not live counters. Open an SVG as text to read its embedded JSON metadata.

| Measure | Definition and source |
| --- | --- |
| Contributions | Sum of the 364 daily counts in the [public GitHub calendar](https://github.com/users/Sam-24-dev/contributions), through the last completed UTC date, inclusive. This is a rolling window of 52 complete seven-day groups, not ISO calendar weeks or the page's annual headline. Only public HTML is read; GitHub may include anonymized private counts in its public calendar. Past dates can be revised. |
| Streaks and activity | A day is active if it has at least one displayed contribution. The ending streak ends at the cutoff; the longest is limited to the same window. The bars show the final 12 groups of seven days, oldest first. The static calendar uses the same 364 intensity levels. The themed animated Snake is generated separately by the existing [Snake workflow](../.github/workflows/snake.yml); its live frame need not match this snapshot. |
| Public repositories | The `public_repos` field from the [public REST user profile](https://api.github.com/users/Sam-24-dev) at collection time, not a count as of the calendar cutoff. |
| Languages | Sum the public [REST language byte counts](https://docs.github.com/en/rest/repos/repos#list-repository-languages) from the six README projects at collection time; show the five largest and group the remainder. Shares are rounded independently to one decimal and may not add to exactly 100%. Bytes are not usage time or proficiency. |
| Collection time | The README shows both Guayaquil (UTC−05:00) and UTC. SVG metadata retains the UTC timestamp, range and aggregates; activity also stores a SHA-256 fingerprint of normalized inputs, not of the entire GitHub HTML response. Identical inputs and cutoff keep the original collection time. |
| WakaTime | A separate historical capture, collected on December 5, 2026 in Guayaquil. The public widget returned coding-time categories, but did not expose exact window boundaries or a source observation timestamp. Its label and values are kept together. The automated job does not call the widget, Vercel, or a private API. |

## Maintain or reproduce

From the repository root with Python 3.11 or newer (standard library only):

```sh
python -B -m unittest discover -s tests -v
python -B scripts/refresh_profile_stats.py
python -B scripts/refresh_profile_stats.py --write
```

The second command is read-only. Use the third only when you intend to update the working tree. The default cutoff is yesterday in UTC. `--cutoff YYYY-MM-DD` can select another completed day only if all 364 dates are present in the public fragment; the endpoint is a rolling view, not a historical archive. A missing day, malformed payload, timeout or rate limit aborts before writing; a verified zero is allowed. No Git credentials are used to read GitHub data. The job makes seven anonymous REST requests (one user and six language endpoints) plus the calendar request. A later query may legitimately differ from the committed snapshot.

## After an approved merge

[Profile Stats](../.github/workflows/profile-stats.yml) runs Wednesdays at 06:27 UTC on the public profile repository's `main`, or through a separately requested manual run on `main`. It uses the standard public-repository GitHub-hosted runner, a six-minute timeout, and no caches or uploaded artifacts. GitHub may delay or skip scheduled runs under load and can disable schedules on inactive public repositories. See [schedule rules](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) and [billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions).

The job checks out without persisted credentials, then compares the README outside the generated markers and allowlists only the README plus the three GitHub SVGs. It publishes all changes in one normal fast-forward commit using the repository-scoped `GITHUB_TOKEN` with only `contents: write`; no change means no commit. If a human commit or Portfolio Quality advances `main` first, the push fails safely and the next scheduled run starts from the new head. No force push or automatic rerun is used. A token-generated push [does not start other push workflows](https://docs.github.com/en/actions/concepts/security/github_token#when-github_token-triggers-workflow-runs). The existing Portfolio Quality, link check, and Snake workflows are unchanged. Branch rules or Actions restrictions can still reject a run; do not broaden permissions to work around them.
