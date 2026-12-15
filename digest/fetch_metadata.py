#!/usr/bin/env python3
"""Fetch PR metadata of matsim-libs from the GitHub API: author handles and open PRs.

Git commits carry whatever name and e-mail a contributor configured. The reports
show GitHub handles instead, which only the API provides. This script runs in
GitHub Actions (workflow pr-metadata.yml), where the built-in token can read the
public matsim-libs repository, and writes metadata/<YYYY-MM>.json:

  {"month": "2026-12", "fetched_at": "...",
   "prs": {"5323": {"login": "...", "bot": false, "labels": [...]}},
   "open_prs": [{"number": 5344, "title": "...", "who": "<login>", "date": "...", ...}] or null}

Open PRs are only listed for the running month and for a month that ended less
than three days ago (the final run on the 1st), because the API only knows the
time of the last update.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

TZ = ZoneInfo("Europe/Berlin")
API = "https://api.github.com"


def get(url: str, token: str):
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {token}",
                                               "Accept": "application/vnd.github+json",
                                               "X-GitHub-Api-Version": "2022-11-28",
                                               "User-Agent": "matsim-changelog"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.load(resp)


def month_window(month: str) -> tuple[datetime, datetime]:
    y, m = (int(x) for x in month.split("-"))
    return datetime(y, m, 1, tzinfo=TZ), datetime(y + (m == 12), m % 12 + 1, 1, tzinfo=TZ)


def merged_prs(repo: str, start: datetime, end: datetime, token: str) -> dict:
    """Merged PRs of the month via the search API; one day of margin on both sides
    (collect.py matches by PR number, so extra entries do no harm)."""
    q = (f"repo:{repo} is:pr is:merged "
         f"merged:{start - timedelta(days=1):%Y-%m-%d}..{end + timedelta(days=1):%Y-%m-%d}")
    out, page = {}, 1
    while True:
        data = get(f"{API}/search/issues?q={urllib.parse.quote(q)}&per_page=100&page={page}", token)
        for it in data["items"]:
            out[str(it["number"])] = {"login": it["user"]["login"], "bot": it["user"].get("type") == "Bot",
                                      "labels": [lb["name"] for lb in it.get("labels", [])]}
        if len(data["items"]) < 100 or page * 100 >= min(data.get("total_count", 0), 1000):
            return out
        page += 1
        time.sleep(2)  # search API: 30 requests per minute


def open_prs(repo: str, since: datetime, token: str) -> list[dict]:
    items = get(f"{API}/repos/{repo}/pulls?state=open&sort=updated&direction=desc&per_page=100", token)
    out = []
    for it in items:  # newest update first
        updated = datetime.fromisoformat(it["updated_at"].replace("Z", "+00:00")).astimezone(TZ)
        if updated < since:
            break
        out.append({"number": it["number"], "title": it["title"], "who": it["user"]["login"],
                    "date": updated.date().isoformat(), "created": it["created_at"][:10],
                    "draft": bool(it.get("draft")), "is_bot": it["user"].get("type") == "Bot"})
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--repo", default="matsim-org/matsim-libs")
    ap.add_argument("--months", nargs="*", help="YYYY-MM … (default: previous and current month)")
    ap.add_argument("--outdir", default="metadata")
    a = ap.parse_args(argv)
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not token:
        sys.exit("GITHUB_TOKEN or GH_TOKEN is required")
    now = datetime.now(TZ)
    months = a.months or [f"{(now.replace(day=1) - timedelta(days=1)):%Y-%m}", f"{now:%Y-%m}"]
    Path(a.outdir).mkdir(parents=True, exist_ok=True)
    for month in months:
        start, end = month_window(month)
        recent = end > now - timedelta(days=3)
        meta = {"repo": a.repo, "month": month, "fetched_at": now.isoformat(timespec="minutes"),
                "prs": merged_prs(a.repo, start, end, token),
                "open_prs": open_prs(a.repo, start, token) if recent else None}
        path = Path(a.outdir) / f"{month}.json"
        path.write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{month}: {len(meta['prs'])} merged PRs, "
              f"{'no' if meta['open_prs'] is None else len(meta['open_prs'])} open PRs -> {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
