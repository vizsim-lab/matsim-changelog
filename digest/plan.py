#!/usr/bin/env python3
"""Decide which reports a run has to create, including months a failed run left out.

usage: python3 digest/plan.py [--today YYYY-MM-DD] [--max-months 3] [--json]

Rules (dates in Europe/Berlin)
  - Every month since the first report up to the previous month needs a final
    report. Months without a report or with a preliminary one are listed as
    "final", oldest first.
  - The running month gets a preliminary report, except on the 1st (it has just
    started).
  - Each listed month's quarter is rebuilt afterwards; digest/quarter.py marks it
    final once its last month has a final report.
  - At most --max-months months per run (finals first); the rest follows in the
    next run.
Also listed: months whose metadata (GitHub handles, open PRs) has to be fetched
again, and the date for "git fetch --shallow-since" that covers all listed months.
"""
from __future__ import annotations

import argparse
import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
BERLIN = ZoneInfo("Europe/Berlin")
MONTH_DIR = re.compile(r"^\d{4}-\d{2}$")


def month_add(month: str, n: int) -> str:
    y, m = map(int, month.split("-"))
    k = y * 12 + (m - 1) + n
    return f"{k // 12:04d}-{k % 12 + 1:02d}"


def quarter_of(month: str) -> str:
    y, m = map(int, month.split("-"))
    return f"{y}-Q{(m - 1) // 3 + 1}"


def month_end(month: str) -> datetime:
    """Start of the following month, Europe/Berlin."""
    y, m = map(int, month_add(month, 1).split("-"))
    return datetime(y, m, 1, tzinfo=BERLIN)


def read_json(path: Path) -> dict | None:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None


def plan(today: date, max_months: int, first: str | None = None) -> dict:
    current = f"{today:%Y-%m}"
    existing = sorted(p.name for p in (ROOT / "reports").iterdir() if p.is_dir() and MONTH_DIR.match(p.name))
    first = first or (existing[0] if existing else month_add(current, -1))
    finals, month = [], first
    while month < current:
        meta = read_json(ROOT / "reports" / month / "meta.json")
        if meta is None or meta.get("preliminary"):
            finals.append(month)
        month = month_add(month, 1)
    preliminary = [] if today.day == 1 else [current]
    todo = (finals + preliminary)[:max_months]
    rest = (finals + preliminary)[max_months:]
    jobs = [{"month": m, "kind": "final" if m in finals else "preliminary"} for m in todo]
    quarters = list(dict.fromkeys(quarter_of(m) for m in todo))
    metadata = []
    for job in jobs:
        meta = read_json(ROOT / "metadata" / f"{job['month']}.json")
        fetched = datetime.fromisoformat(meta["fetched_at"]).astimezone(BERLIN) if meta and meta.get("fetched_at") else None
        if job["kind"] == "final":
            stale = fetched is None or fetched < month_end(job["month"])
        else:
            stale = fetched is None or fetched.date() != today
        if stale:
            metadata.append(job["month"])
    shallow = None
    if todo:
        y, m = map(int, todo[0].split("-"))
        shallow = (date(y, m, 1) - timedelta(days=10)).isoformat()
    return {"today": today.isoformat(), "jobs": jobs, "quarters": quarters, "postponed": rest,
            "metadata_needed": metadata, "shallow_since": shallow}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--today", help="YYYY-MM-DD, default: today in Europe/Berlin")
    ap.add_argument("--max-months", type=int, default=3)
    ap.add_argument("--first", help="first month that should have a report (default: oldest in reports/)")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    today = date.fromisoformat(args.today) if args.today else datetime.now(BERLIN).date()
    p = plan(today, args.max_months, args.first)
    if args.json:
        print(json.dumps(p, indent=1))
        return 0
    print(f"today {p['today']} (Europe/Berlin)")
    if not p["jobs"]:
        print("nothing to do")
    for j in p["jobs"]:
        print(f"month   {j['month']}  {j['kind']}")
    for q in p["quarters"]:
        print(f"quarter {q}")
    if p["postponed"]:
        print("postponed to the next run: " + ", ".join(p["postponed"]))
    print("metadata to fetch: " + (" ".join(p["metadata_needed"]) or "none"))
    if p["shallow_since"]:
        print(f"git fetch --shallow-since={p['shallow_since']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
