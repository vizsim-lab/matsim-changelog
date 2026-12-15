#!/usr/bin/env python3
"""Write the report index: a table of all months, newest first.

Reads reports/<YYYY-MM>/meta.json (written by render.py --meta) and updates
  - reports/README.md
  - the block between <!-- reports:start --> and <!-- reports:end --> in README.md
"""
from __future__ import annotations

import json
import re
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def table(rows: list[tuple[str, dict]], prefix: str) -> str:
    out = ["| Month | Status | PRs | Breaking (flagged) | Report |", "|---|---|---:|---:|---|"]
    for month, m in rows:
        status = "final"
        if m["preliminary"]:
            d = datetime.fromisoformat(m["generated_at"])
            status = f"preliminary, as of {d:%b} {d.day}"
        base = f"{prefix}{month}/matsim-libs-digest-{month}"
        out.append(f"| {m['period']} | {status} | {m['prs']} | {m['breaking']} ({m['breaking_flagged']}) | "
                   f"[PDF]({base}.pdf) · [Markdown]({base}.md) |")
    return "\n".join(out)


def main() -> int:
    rows = []
    for meta in sorted((ROOT / "reports").glob("*/meta.json"), reverse=True):
        rows.append((meta.parent.name, json.loads(meta.read_text(encoding="utf-8"))))
    (ROOT / "reports" / "README.md").write_text(
        "# Reports\n\nMonthly change digests of matsim-org/matsim-libs, newest first.\n\n"
        + table(rows, "") + "\n", encoding="utf-8")
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    block = "<!-- reports:start -->\n" + table(rows, "reports/") + "\n<!-- reports:end -->"
    text = re.sub(r"<!-- reports:start -->.*?<!-- reports:end -->", lambda _: block, text, flags=re.S)
    readme.write_text(text, encoding="utf-8")
    print(f"{len(rows)} reports indexed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
