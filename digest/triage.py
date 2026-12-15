#!/usr/bin/env python3
"""Compact overview of one month for the assessment: one line per PR.

usage: python3 digest/triage.py work/<YYYY-MM>.json [--assessment assessments/<YYYY-MM>.json]
                                [--details] [--only 4712,4713]

Line format:
  *#4738 03-04 feat(core)  modular backpack routes | core | c+1234/-56 | D3 R1 P5 E:… | h:h/y | handle
  '*'      candidate worth reading the diff (signals or more than 25 lines of production code)
  c+/-     changed lines of production code (main and resources, without tests)
  signals  D deleted classes, R renamed classes, P changed public signatures, CP changed config
           parameters, C: config groups, F: file formats (DTD/XSD), E: events, IO readers/writers,
           API core API packages
  h:x/y    heuristic impact/breaking; a:x/y when --assessment is given (the current judgement)
--details prints for candidates the start of the description and the signals, and for every PR
the major dependency updates.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import render  # noqa: E402


def signals(p: dict) -> str:
    s = p["signals"]
    out = []
    if s.get("deleted_classes"):
        out.append(f"D{len(s['deleted_classes'])}")
    if s.get("renamed_classes"):
        out.append(f"R{len(s['renamed_classes'])}")
    if s.get("public_signatures_changed"):
        out.append(f"P{s['public_signatures_changed']}")
    if s.get("config_params_changed"):
        out.append(f"CP{len(s['config_params_changed'])}")
    if s.get("config_groups"):
        out.append("C:" + ",".join(g.replace("ConfigGroup", "CG") for g in s["config_groups"][:3]))
    if s.get("file_format"):
        out.append("F:" + ",".join(s["file_format"][:2]))
    if s.get("events"):
        out.append("E:" + ",".join(e.replace("Event", "") for e in s["events"][:3]))
    if s.get("io"):
        out.append("IO")
    if s.get("core_api"):
        out.append("API")
    return " ".join(out)


def candidate(p: dict) -> bool:
    a, d = render.code_lines(p)
    s = p["signals"]
    return (not p["is_bot"]) and bool(
        p["breaking_marker"] or s.get("deleted_classes") or s.get("renamed_classes")
        or s.get("public_signatures_changed", 0) >= 2 or s.get("config_params_changed") or s.get("config_groups")
        or s.get("file_format") or s.get("events")
        or (p["type"] in ("feat", "fix", "refactor", "perf", None) and a + d >= 25))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("data", help="work/<YYYY-MM>.json (with descriptions) or reports/<YYYY-MM>/data.json")
    ap.add_argument("--assessment")
    ap.add_argument("--details", action="store_true")
    ap.add_argument("--only", help="comma-separated PR numbers")
    args = ap.parse_args(argv)
    data = json.loads(Path(args.data).read_text(encoding="utf-8"))
    a = json.loads(Path(args.assessment).read_text(encoding="utf-8")) if args.assessment else None
    only = {int(x) for x in args.only.split(",")} if args.only else None
    bodies = {p["number"]: p.get("body") or "" for p in data["prs"]}
    prs = render.enrich(data, a)
    n_cand = 0
    for p in prs:
        if only and p["number"] not in only:
            continue
        ca, cd = render.code_lines(p)
        t = (p["type"] or "-") + (f"({'|'.join(p['scopes'])})" if p["scopes"] else "") + ("!" if p["breaking_marker"] else "")
        j = p["j"]
        tag = "h" if j.get("heuristic") else "a"
        cand = candidate(p)
        n_cand += cand
        print(f"{'*' if cand else ' '}#{p['number']} {p['merged_at'][5:10]} {t[:24]:24} {p['description'][:78]:78} | "
              f"{p['area'][:16]:16} | c+{ca}/-{cd} | {signals(p)} | {tag}:{j['impact'][0]}/{j['breaking'][0]} | "
              f"{p['author']}")
        if not args.details:
            continue
        majors = [f"{x['name']} {x['from']} -> {x['to']}" for x in p["dependencies"] if x["major"]]
        if majors:
            print("     major updates: " + "; ".join(majors))
        if not cand:
            continue
        body = re.sub(r"\s+", " ", bodies.get(p["number"], ""))
        if body:
            print("     > " + body[:240] + (" […]" if len(body) > 240 else ""))
        s = p["signals"]
        for key in ("deleted_classes", "renamed_classes", "config_params_changed"):
            if s.get(key):
                print(f"     {key}: {s[key][:5]}")
        if s.get("public_signatures_examples") and s.get("public_signatures_changed", 0) >= 2:
            print("     changed signatures: " + " || ".join(x[:90] for x in s["public_signatures_examples"][:3]))
        if p.get("breaking_text"):
            print("     BREAKING: " + p["breaking_text"][:240])
    print(f"\n{len(prs)} PRs, {n_cand} candidates (*)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    import signal
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)  # quiet when piped into head
    raise SystemExit(main())
