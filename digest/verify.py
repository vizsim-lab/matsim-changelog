#!/usr/bin/env python3
"""Check monthly and quarterly reports before they are pushed.

usage: python3 digest/verify.py --repo ../matsim-libs --month 2026-12 [--month …] [--quarter 2026-Q4 …]

Month checks
  - PR count and lines +/- of reports/<M>/data.json equal the first-parent history
    of main in the month (Europe/Berlin, end exclusive), every PR commit included
  - every PR has a valid judgement in assessments/<M>.json, and every PR with impact
    high/medium or breaking yes/possible belongs to a topic
  - the PDF exists and links every merged PR; links only point to matsim-libs or to
    this repository
  - meta.json matches the data; no author "unknown"
  - privacy: no e-mail addresses in the published files, no author handle in the texts
Quarter checks
  - the quarterly assessment has a line for every breaking change (quarter.py --check)
  - meta.json of the quarter adds up to the monthly reports; PDF links as above
Exit code 1 if anything fails.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import quarter as Q  # noqa: E402
import render as R  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
IMPACTS, BREAKING = {"high", "medium", "low"}, {"yes", "possible", "no"}
AFFECTS = {"API", "Config", "Input", "Output", "Events", "Results", "Build", "Input/Output"}
LINK_OK = re.compile(r"https://github\.com/(matsim-org/matsim-libs(/pull/\d+)?|vizsim-lab/matsim-changelog(/.*)?)$")
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")


class Report:
    def __init__(self) -> None:
        self.failed = 0

    def check(self, ok: bool, label: str, detail: str = "") -> None:
        self.failed += not ok
        print(f"  {'ok  ' if ok else 'FAIL'} {label}" + (f": {detail}" if detail and not ok else ""))


def pdf_links(path: Path) -> set[str]:
    from pypdf import PdfReader
    links = set()
    for page in PdfReader(str(path)).pages:
        for annot in page.get("/Annots") or []:
            action = annot.get_object().get("/A")
            if action and "/URI" in action:
                links.add(str(action["/URI"]))
    return links


def git_truth(repo: str, since: str, until: str) -> tuple[list[str], int, int]:
    out = subprocess.run(["git", "-C", repo, "log", "--first-parent", "--format=%H %cI", "origin/main"],
                         capture_output=True, text=True, check=True).stdout
    from datetime import datetime
    lo, hi = datetime.fromisoformat(since), datetime.fromisoformat(until)
    shas = [line.split()[0] for line in out.splitlines()
            if line and lo <= datetime.fromisoformat(line.split()[1]) < hi]
    added = deleted = 0
    for sha in shas:
        st = subprocess.run(["git", "-C", repo, "diff", "--shortstat", f"{sha}^1", sha],
                            capture_output=True, text=True).stdout
        a, d = re.search(r"(\d+) insertion", st), re.search(r"(\d+) deletion", st)
        added += int(a.group(1)) if a else 0
        deleted += int(d.group(1)) if d else 0
    return shas, added, deleted


def texts_of(a: dict) -> str:
    parts = list(a.get("tldr", [])) + list(a.get("highlights", [])) + [a.get("dependencies_note") or ""]
    parts += list(a.get("breaking", {}).values()) + list(a.get("notable", {}).values())
    for t in a.get("topics", []):
        parts += [t.get("title") or "", t.get("summary") or "", t.get("action") or ""]
        parts += [it.get("text") or "" for it in t.get("items", [])]
    return "\n".join(parts)


def handles_in(text: str, handles: set[str]) -> list[str]:
    return sorted(h for h in handles if len(h) > 3 and re.search(rf"(?<![\w/.@-]){re.escape(h)}(?![\w-])", text, re.I))


def all_handles() -> set[str]:
    hs = set()
    for f in ROOT.glob("reports/*/data.json"):
        hs |= {p["author"].replace("[bot]", "") for p in json.loads(f.read_text(encoding="utf-8"))["prs"]}
    return hs - {"unknown"}


def verify_month(month: str, repo: str, rep: Report, handles: set[str]) -> None:
    print(f"month {month}")
    d = json.loads((ROOT / "reports" / month / "data.json").read_text(encoding="utf-8"))
    a_path = ROOT / "assessments" / f"{month}.json"
    try:
        a = json.loads(a_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        rep.check(False, "assessment readable", str(e))
        return
    prs, nums = d["prs"], {p["number"] for p in d["prs"]}
    shas, g_add, g_del = git_truth(repo, d["since"], d["until"])
    rep.check(len(shas) == len(prs) and {p["sha"] for p in prs} == set(shas), "PRs match git history",
              f"{len(prs)} in data, {len(shas)} first-parent commits")
    add, dele = sum(p["added"] for p in prs), sum(p["deleted"] for p in prs)
    rep.check((add, dele) == (g_add, g_del), "lines match git", f"+{add}/-{dele} vs git +{g_add}/-{g_del}")
    judged = {int(k): v for k, v in a.get("prs", {}).items()}
    rep.check(not (nums - set(judged)), "every PR assessed", f"missing {sorted(nums - set(judged))}")
    rep.check(not (set(judged) - nums), "no assessment for other PRs", f"{sorted(set(judged) - nums)}")
    bad = [n for n, j in judged.items() if R.NORMALIZE.get(j.get("impact"), j.get("impact")) not in IMPACTS
           or R.NORMALIZE.get(j.get("breaking"), j.get("breaking")) not in BREAKING
           or not set(R.NORMALIZE.get(x, x) for x in j.get("affects", [])) <= AFFECTS]
    rep.check(not bad, "judgements use the allowed values", f"{bad}")
    in_topics = {n for t in a.get("topics", []) for n in t.get("prs", [])}
    important = {n for n, j in judged.items()
                 if R.NORMALIZE.get(j.get("impact"), j.get("impact")) in ("high", "medium")
                 or R.NORMALIZE.get(j.get("breaking"), j.get("breaking")) in ("yes", "possible")}
    rep.check(not (important - in_topics), "important PRs are in a topic", f"{sorted(important - in_topics)}")
    rep.check(not (in_topics - nums), "topics only list PRs of the month", f"{sorted(in_topics - nums)}")
    pdf = ROOT / "reports" / month / f"matsim-libs-digest-{month}.pdf"
    if pdf.exists():
        links = pdf_links(pdf)
        linked = {int(x) for u in links for x in re.findall(r"/pull/(\d+)$", u)}
        rep.check(not (nums - linked), "PDF links every PR", f"unlinked {sorted(nums - linked)}")
        odd = sorted(u for u in links if not LINK_OK.match(u))
        rep.check(not odd, "PDF links point to known places", f"{odd[:5]}")
    else:
        rep.check(False, "PDF exists", str(pdf.relative_to(ROOT)))
    meta = json.loads((ROOT / "reports" / month / "meta.json").read_text(encoding="utf-8"))
    rep.check(meta["prs"] == len(prs) and meta["preliminary"] == bool(d.get("preliminary")), "meta.json matches data")
    unknown = [p["number"] for p in prs if p["author"] in ("", "unknown") or "@" in p["author"]]
    rep.check(not unknown, "every author has a handle", f"{unknown}")
    published = "".join(f.read_text(encoding="utf-8") for f in (ROOT / "reports" / month).glob("*.*")
                        if f.suffix in (".json", ".md")) + a_path.read_text(encoding="utf-8")
    rep.check(not EMAIL.findall(published), "no e-mail addresses", f"{EMAIL.findall(published)[:3]}")
    rep.check("body" not in {k for p in prs for k in p}, "published data has no PR descriptions")
    named = handles_in(texts_of(a), handles)
    rep.check(not named, "texts name no contributor", f"{named}")


def verify_quarter(quarter: str, rep: Report, handles: set[str]) -> None:
    print(f"quarter {quarter}")
    months, qa = Q.load(quarter)
    problems = Q.check(months, qa, strict=False)
    rep.check(not problems, "quarterly assessment complete", "; ".join(problems))
    meta_path = ROOT / "reports" / quarter / "meta.json"
    if not meta_path.exists():
        rep.check(False, "quarterly report rendered", str(meta_path.relative_to(ROOT)))
        return
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    monthly = [json.loads((ROOT / "reports" / m["month"] / "meta.json").read_text(encoding="utf-8")) for m in months]
    for key in ("prs", "breaking", "breaking_flagged", "possible", "added", "deleted"):
        rep.check(meta[key] == sum(x[key] for x in monthly), f"quarter {key} = sum of months",
                  f"{meta[key]} vs {sum(x[key] for x in monthly)}")
    rep.check(meta["months"] == [m["month"] for m in months], "quarter covers the reported months")
    pdf = ROOT / "reports" / quarter / f"matsim-libs-digest-{quarter}.pdf"
    odd = sorted(u for u in pdf_links(pdf) if not LINK_OK.match(u)) if pdf.exists() else ["missing PDF"]
    rep.check(not odd, "PDF links point to known places", f"{odd[:5]}")
    named = handles_in(texts_of(qa), handles)
    rep.check(not named, "texts name no contributor", f"{named}")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--repo", default=str(ROOT.parent / "matsim-libs"), help="matsim-libs clone")
    ap.add_argument("--month", action="append", default=[])
    ap.add_argument("--quarter", action="append", default=[])
    args = ap.parse_args(argv)
    rep, handles = Report(), all_handles()
    for m in args.month:
        verify_month(m, args.repo, rep, handles)
    for q in args.quarter:
        verify_quarter(q, rep, handles)
    print("all checks passed" if not rep.failed else f"{rep.failed} check(s) failed")
    return 1 if rep.failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
