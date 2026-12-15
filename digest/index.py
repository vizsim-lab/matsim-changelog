#!/usr/bin/env python3
"""Write the report index: tables of all quarters and months, newest first.

Reads reports/<YYYY-MM>/meta.json (written by render.py --meta) and
reports/<YYYY>-Q<n>/meta.json (written by quarter.py) and updates
  - reports/README.md
  - the blocks between <!-- quarters:start --> / <!-- quarters:end --> and
    <!-- reports:start --> / <!-- reports:end --> in README.md
"""
from __future__ import annotations

import json
import re
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MONTH_DIR = re.compile(r"^\d{4}-\d{2}$")
QUARTER_DIR = re.compile(r"^\d{4}-Q[1-4]$")


def status(m: dict) -> str:
    if not m["preliminary"]:
        return "final"
    d = datetime.fromisoformat(m["generated_at"])
    return f"preliminary, as of {d:%b} {d.day}"


def links(prefix: str, name: str) -> str:
    base = f"{prefix}{name}/matsim-libs-digest-{name}"
    return f"[PDF]({base}.pdf) · [Markdown]({base}.md)"


def month_table(rows: list[tuple[str, dict]], prefix: str) -> str:
    out = ["| Month | Status | PRs | Breaking (flagged) | Report |", "|---|---|---:|---:|---|"]
    for name, m in rows:
        out.append(f"| {m['period']} | {status(m)} | {m['prs']} | {m['breaking']} ({m['breaking_flagged']}) | "
                   f"{links(prefix, name)} |")
    return "\n".join(out)


def quarter_table(rows: list[tuple[str, dict]], prefix: str) -> str:
    out = ["| Quarter | Status | PRs | Breaking (flagged) | Possibly breaking | Report |",
           "|---|---|---:|---:|---:|---|"]
    for name, m in rows:
        out.append(f"| {m['period']} ({m['span']}) | {status(m)} | {m['prs']} | {m['breaking']} "
                   f"({m['breaking_flagged']}) | {m['possible']} | {links(prefix, name)} |")
    return "\n".join(out)


def collect(pattern: re.Pattern) -> list[tuple[str, dict]]:
    rows = []
    for meta in sorted((ROOT / "reports").glob("*/meta.json"), reverse=True):
        if pattern.match(meta.parent.name):
            rows.append((meta.parent.name, json.loads(meta.read_text(encoding="utf-8"))))
    return rows


def replace_block(text: str, tag: str, block: str) -> str:
    pattern = rf"<!-- {tag}:start -->.*?<!-- {tag}:end -->"
    if not re.search(pattern, text, flags=re.S):
        raise SystemExit(f"README.md has no <!-- {tag}:start --> block")
    return re.sub(pattern, lambda _: f"<!-- {tag}:start -->\n{block}\n<!-- {tag}:end -->", text, flags=re.S)


def main() -> int:
    months, quarters = collect(MONTH_DIR), collect(QUARTER_DIR)
    parts = ["# Reports", ""]
    if quarters:
        parts += ["## Quarterly", "", "Compact summaries of three months each, newest first.", "",
                  quarter_table(quarters, ""), ""]
    parts += ["## Monthly", "", "All merged pull requests of one month, newest first.", "", month_table(months, ""), ""]
    (ROOT / "reports" / "README.md").write_text("\n".join(parts), encoding="utf-8")
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    text = replace_block(text, "reports", month_table(months, "reports/"))
    if quarters:
        text = replace_block(text, "quarters", quarter_table(quarters, "reports/"))
    readme.write_text(text, encoding="utf-8")
    print(f"{len(quarters)} quarterly and {len(months)} monthly reports indexed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
