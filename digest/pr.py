#!/usr/bin/env python3
"""Show one merged PR: facts, description and its diff against the first parent.

usage: python3 digest/pr.py <number> [--repo ../matsim-libs] [--diff] [--stat]
                            [--main-only] [--path GLOB ...] [--file PATH]

The merge commit is taken from work/*.json or reports/*/data.json, so the lookup
also works for the rare PRs merged as real merge commits (their subject does not
end in "(#<number>)"). The diff is always taken against the first parent, which
is the state of main before the merge.

  --diff        unified diff (production code and resources only with --main-only)
  --stat        diffstat
  --path GLOB   limit the diff to paths matching GLOB (git pathspec, repeatable)
  --file PATH   print PATH as it is after the merge
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def find(number: int) -> tuple[dict, str] | tuple[None, None]:
    """The PR record; work/ files first because they contain the description."""
    for pattern in ("work/*.json", "reports/*/data.json"):
        for f in sorted(ROOT.glob(pattern), reverse=True):
            try:
                data = json.loads(f.read_text(encoding="utf-8"))
            except (json.JSONDecodeError, OSError):
                continue
            for p in data.get("prs", []):
                if p["number"] == number:
                    return p, str(f.relative_to(ROOT))
    return None, None


def git(repo: str, *args: str) -> str:
    r = subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(f"git {' '.join(args)} failed: {r.stderr.strip()}")
    return r.stdout


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("number", type=int)
    ap.add_argument("--repo", default=str(ROOT.parent / "matsim-libs"), help="matsim-libs clone")
    ap.add_argument("--diff", action="store_true")
    ap.add_argument("--stat", action="store_true")
    ap.add_argument("--main-only", action="store_true", help="only src/main paths")
    ap.add_argument("--path", action="append", default=[])
    ap.add_argument("--file")
    args = ap.parse_args(argv)
    p, source = find(args.number)
    if p is None:
        print(f"#{args.number} not found in work/ or reports/ (collect the month first)", file=sys.stderr)
        return 1
    sha = p["sha"]
    print(f"#{p['number']}  {p['title']}")
    print(f"merged {p['merged_at']}  author {p['author']}  sha {sha[:10]}  ({source})")
    if p.get("maven_version"):
        print(f"maven {p['maven_version']}")
    if p.get("breaking_text"):
        print(f"BREAKING: {p['breaking_text']}")
    if p.get("body"):
        print("\n" + p["body"].strip() + "\n")
    print("files:")
    for f in p["files"]:
        print(f"  {f['kind']:9} {f['area'][:22]:22} +{f['added']:<5} -{f['deleted']:<5} {f['path']}")
    if args.stat or args.diff or args.file:
        parents = git(args.repo, "rev-list", "--parents", "-n", "1", sha).split()[1:]
        if not parents:
            raise SystemExit(f"{sha[:10]} has no parent in the clone; fetch more history (--shallow-since)")
        spec = list(args.path) or (["*/src/main/*"] if args.main_only else [])
        if args.stat:
            print(git(args.repo, "diff", "--stat=160", parents[0], sha, "--", *spec))
        if args.diff:
            print(git(args.repo, "diff", parents[0], sha, "--", *spec))
        if args.file:
            print(git(args.repo, "show", f"{sha}:{args.file}"))
    return 0


if __name__ == "__main__":
    import signal
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)  # quiet when piped into head
    raise SystemExit(main())
