#!/usr/bin/env python3
"""Collect merged pull requests of matsim-org/matsim-libs from a local git clone.

No GitHub API is needed: matsim-libs merges PRs as squash commits whose subject is
the PR title in Conventional-Commits form, e.g.

    fix(drt)!: wait time counts from the earliest departure (#5323)

and whose body carries the PR's commit messages, including any
"BREAKING CHANGE:" footer. Everything the report needs (PR number, type, scope,
breaking flag, author, merge time, changed files, lines added/removed) can be
read from `git log` and `git diff` on the first-parent history of main.

Usage:
    python collect.py --repo ../matsim-libs --since 2026-12-01 --until 2026-12-16 \
        --out data/prs.json
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from collections import defaultdict
from datetime import datetime
from zoneinfo import ZoneInfo

TZ = ZoneInfo("Europe/Berlin")

CC_RE = re.compile(
    r"^(?P<type>[A-Za-z]+)(?:\((?P<scope>[^)]*)\))?(?P<bang>!)?:\s*(?P<desc>.+)$"
)
PR_SQUASH_RE = re.compile(r"\s*\(#(?P<num>\d+)\)\s*$")
PR_MERGE_RE = re.compile(r"^Merge pull request #(?P<num>\d+) from (?P<branch>\S+)")
BREAKING_FOOTER_RE = re.compile(
    r"^BREAKING[ -]CHANGE:\s*(?P<text>.+?)(?:\n\s*\n|\Z)", re.M | re.S
)
# a squashed commit inside the PR that itself is marked breaking: "* feat(x)!: ..."
BREAKING_BULLET_RE = re.compile(r"^\*\s+[a-z]+(?:\([^)]*\))?!:", re.M)
DEP_UPDATE_RE = re.compile(r"^Updates `(?P<name>[^`]+)` from (?P<old>\S+) to (?P<new>\S+)", re.M)
DEP_META_RE = re.compile(
    r"- dependency-name: (?P<name>\S+)\n(?:\s+[a-z-]+: .*\n)*?\s+update-type: version-update:semver-(?P<kind>\w+)"
)


# Changes to these signals hint at something users of MATSim might notice.
PUBLIC_DECL_RE = re.compile(
    r"^\s*public\s+(?:static\s+|final\s+|abstract\s+|default\s+|synchronized\s+|sealed\s+|non-sealed\s+)*"
    r"(?:class|interface|enum|record|@interface|<[^>]+>\s*\S+|[\w.<>\[\], ?]+)\s+\w+\s*[({<]"
)
CONFIG_PARAM_RE = re.compile(r"@Parameter\b|@StringGetter\(|@StringSetter\(|static\s+final\s+String\s+\w+\s*=")


def git(repo: str, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", repo, *args], check=True, capture_output=True, text=True
    ).stdout


def classify_path(path: str) -> tuple[str, str, str]:
    """Return (area, area_kind, file_kind) for a repository path.

    area      core | <contrib name> | ci | build | examples | ...
    area_kind core | contrib | infra | other
    file_kind main | resources | test | testdata | build | docs | other
    """
    parts = path.split("/")
    if parts[0] == "matsim":
        area, area_kind, rest = "core", "core", parts[1:]
    elif parts[0] == "contribs" and len(parts) > 2:
        area, area_kind, rest = parts[1], "contrib", parts[2:]
    elif parts[0] == "contribs":
        area, area_kind, rest = "build", "infra", parts[1:]
    elif parts[0] == ".github":
        area, area_kind, rest = "ci", "infra", parts[1:]
    elif parts[0] == ".mvn":
        area, area_kind, rest = "build", "infra", parts[1:]
    elif len(parts) == 1:
        area, area_kind, rest = "build", "infra", parts
    else:
        area, area_kind, rest = parts[0], "other", parts[1:]

    r = "/".join(rest)
    if r.startswith("src/main/java/"):
        kind = "main"
    elif r.startswith("src/main/resources/"):
        kind = "resources"
    elif r.startswith("src/test/"):
        kind = "test"
    elif r.startswith("test/") or (area == "examples" and r.startswith("scenarios/")):
        kind = "testdata"
    elif r.endswith("pom.xml") or r in ("Makefile",):
        kind = "build"
    elif r.endswith(".md") or r.startswith("docs/") or r.endswith(".txt"):
        kind = "docs"
    else:
        kind = "other"
    if area == "ci":
        kind = "build"
    return area, area_kind, kind


def parse_numstat_z(raw: str) -> list[dict]:
    """Parse `git diff --numstat -z -M` output (handles renames)."""
    out, toks, i = [], raw.split("\0"), 0
    while i < len(toks):
        tok = toks[i]
        if not tok:
            i += 1
            continue
        added, deleted, path = tok.split("\t", 2)
        old = None
        if path == "":  # rename: next two tokens are old and new path
            old, path = toks[i + 1], toks[i + 2]
            i += 3
        else:
            i += 1
        out.append({
            "path": path,
            "old_path": old,
            "added": int(added) if added != "-" else 0,
            "deleted": int(deleted) if deleted != "-" else 0,
            "binary": added == "-",
        })
    return out


def parse_name_status_z(raw: str) -> dict[str, str]:
    toks, i, status = raw.split("\0"), 0, {}
    while i < len(toks):
        st = toks[i]
        if not st:
            i += 1
            continue
        if st[0] in "RC":
            status[toks[i + 2]] = st[0]
            i += 3
        else:
            status[toks[i + 1]] = st[0]
            i += 2
    return status


def diff_signals(repo: str, parent: str, sha: str, files: list[dict]) -> dict:
    """Heuristic hints that a PR touches something users notice."""
    sig: dict[str, object] = {}
    main_java = [f for f in files if f["kind"] == "main" and f["path"].endswith(".java")]

    if any(f["area"] == "core" and "/org/matsim/api/" in f["path"] for f in main_java):
        sig["core_api"] = True
    if any(f["path"].endswith((".dtd", ".xsd")) for f in files):
        sig["file_format"] = sorted({f["path"].rsplit("/", 1)[-1] for f in files if f["path"].endswith((".dtd", ".xsd"))})
    if any(re.search(r"(Writer|Reader|Parser|Handler)(V\d+)?\.java$", f["path"]) for f in main_java):
        sig["io"] = True
    if any(f["path"].endswith("Event.java") for f in main_java):
        sig["events"] = sorted({f["path"].rsplit("/", 1)[-1][:-5] for f in main_java if f["path"].endswith("Event.java")})
    deleted = [f["path"] for f in main_java if f["status"] == "D"]
    renamed = [f"{f['old_path']} -> {f['path']}" for f in main_java if f["status"] == "R"]
    if deleted:
        sig["deleted_classes"] = [p.rsplit("/", 1)[-1] for p in deleted]
    if renamed:
        sig["renamed_classes"] = [r.rsplit("/", 1)[-1] for r in renamed]

    if main_java:
        diff = git(repo, "diff", "-U0", "-M", parent, sha, "--", *[f["path"] for f in main_java]
                   + [f["old_path"] for f in main_java if f.get("old_path")])
        removed_pub, added_pub = [], set()
        removed_cfg, added_cfg = [], set()
        cur = ""
        for line in diff.splitlines():
            if line.startswith("+++ "):
                cur = line[6:] if line.startswith("+++ b/") else cur
                continue
            if line.startswith(("--- ", "@@", "diff ", "index ")):
                continue
            if line.startswith("-"):
                body = line[1:].strip()
                if PUBLIC_DECL_RE.match(body):
                    removed_pub.append(body)
                if "ConfigGroup" in cur and CONFIG_PARAM_RE.search(body):
                    removed_cfg.append(body)
            elif line.startswith("+"):
                body = line[1:].strip()
                if PUBLIC_DECL_RE.match(body):
                    added_pub.add(body)
                if "ConfigGroup" in cur and CONFIG_PARAM_RE.search(body):
                    added_cfg.add(body)
        changed_pub = [b for b in removed_pub if b not in added_pub]
        if changed_pub:
            sig["public_signatures_changed"] = len(changed_pub)
            sig["public_signatures_examples"] = changed_pub[:6]
        changed_cfg = [b for b in removed_cfg if b not in added_cfg]
        if changed_cfg:
            sig["config_params_changed"] = changed_cfg[:6]
        if any(f["path"].endswith("ConfigGroup.java") for f in main_java):
            sig["config_groups"] = sorted({f["path"].rsplit("/", 1)[-1][:-5] for f in main_java if f["path"].endswith("ConfigGroup.java")})
    return sig


DEP_SINGLE_RE = re.compile(
    r"^Bumps (?:\[(?P<link>[^\]]+)\]\([^)]*\)|(?P<plain>[\w.\-]+:[\w.\-]+|[\w.\-]+/[\w.\-]+)) "
    r"from (?P<old>\S+?) to (?P<new>\S+?)\.?$", re.M)


def parse_dependabot(body: str) -> list[dict]:
    updates, seen = [], set()
    majors = {m["name"] for m in DEP_META_RE.finditer(body) if m["kind"] == "major"}
    found = [(m["name"], m["old"], m["new"]) for m in DEP_UPDATE_RE.finditer(body)]
    if not found:  # single update: "Bumps group:artifact from 1.0 to 1.1."
        found = [(m["link"] or m["plain"], m["old"], m["new"]) for m in DEP_SINGLE_RE.finditer(body)]
    for name, old, new in found:
        if name in seen:
            continue
        seen.add(name)
        updates.append({"name": name, "from": old, "to": new, "major": name in majors})
    return updates


def collect(repo: str, ref: str, since: datetime, until: datetime, url: str) -> dict:
    fmt = "%H%x1f%P%x1f%an%x1f%ae%x1f%cI%x1f%B%x1e"
    raw = git(repo, "log", "--first-parent", f"--since={since.isoformat()}",
              f"--until={until.isoformat()}", f"--format={fmt}", ref)
    prs = []
    for rec in raw.split("\x1e"):
        rec = rec.strip("\n")
        if not rec:
            continue
        sha, parents, an, ae, cdate, msg = rec.split("\x1f")
        parent = parents.split()[0]
        subject, _, body = msg.partition("\n")
        body = body.strip()

        m_merge = PR_MERGE_RE.match(subject)
        m_squash = PR_SQUASH_RE.search(subject)
        if m_merge:  # classic merge commit: title is the first body line
            number = int(m_merge["num"])
            title = body.split("\n", 1)[0].strip()
            body = body.split("\n", 1)[1].strip() if "\n" in body else ""
        elif m_squash:
            number = int(m_squash["num"])
            title = PR_SQUASH_RE.sub("", subject).strip()
        else:  # direct push to main without PR
            number, title = None, subject.strip()

        cc = CC_RE.match(title)
        ctype = cc["type"].lower() if cc else None
        scopes = [s.strip() for s in re.split(r"[|,/]", cc["scope"])] if cc and cc["scope"] else []
        desc = cc["desc"].strip() if cc else title
        footer = BREAKING_FOOTER_RE.search(body)
        breaking_text = " ".join(footer["text"].split()) if footer else None

        numstat = parse_numstat_z(git(repo, "diff", "--numstat", "-z", "-M", parent, sha))
        status = parse_name_status_z(git(repo, "diff", "--name-status", "-z", "-M", parent, sha))
        files = []
        for f in numstat:
            area, area_kind, kind = classify_path(f["path"])
            files.append({**f, "status": status.get(f["path"], "M"), "area": area,
                          "area_kind": area_kind, "kind": kind})

        by_kind = defaultdict(lambda: [0, 0])
        by_area = defaultdict(lambda: [0, 0, 0])
        for f in files:
            by_kind[f["kind"]][0] += f["added"]
            by_kind[f["kind"]][1] += f["deleted"]
            a = by_area[f["area"]]
            a[0] += f["added"]; a[1] += f["deleted"]; a[2] += 1
        areas = sorted(by_area.items(), key=lambda kv: -(kv[1][0] + kv[1][1]))
        area_kinds = {f["area"]: f["area_kind"] for f in files}

        merged = datetime.fromisoformat(cdate).astimezone(TZ)
        is_bot = an.endswith("[bot]")
        # each merge is deployed as <pom version without SNAPSHOT>PR<number> (workflow deploy-on-pr-merge)
        pom = re.search(r"<version>([^<]+)</version>", git(repo, "show", f"{sha}:pom.xml"))
        maven = pom.group(1).replace("SNAPSHOT", f"PR{number}") if pom and number else None
        pr = {
            "number": number,
            "maven_version": maven,
            "url": f"{url}/pull/{number}" if number else f"{url}/commit/{sha}",
            "sha": sha,
            "merged_at": merged.isoformat(),
            # replaced by the GitHub handle in privatize(); never written out
            "author": an,
            "author_email": ae,
            "is_bot": is_bot,
            "title": title,
            "description": desc,
            "type": ctype,
            "scopes": scopes,
            "conventional": bool(cc),
            "breaking_marker": bool(cc and cc["bang"]) or bool(footer) or bool(BREAKING_BULLET_RE.search(body)),
            "breaking_text": breaking_text,
            "body": body,
            "areas": [{"area": a, "kind": area_kinds[a], "added": v[0], "deleted": v[1], "files": v[2]}
                      for a, v in areas],
            "added": sum(f["added"] for f in files),
            "deleted": sum(f["deleted"] for f in files),
            "files_changed": len(files),
            "by_kind": {k: {"added": v[0], "deleted": v[1]} for k, v in by_kind.items()},
            "files": files,
            "signals": diff_signals(repo, parent, sha, files),
            "dependencies": parse_dependabot(body) if is_bot and "dependabot" in an else [],
        }
        prs.append(pr)

    prs.sort(key=lambda p: p["merged_at"])
    pom_version = re.search(r"<version>([^<]+)</version>", git(repo, "show", f"{ref}:pom.xml"))
    head_date = datetime.fromisoformat(git(repo, "log", "-1", "--format=%cI", ref).strip()).astimezone(TZ)
    now = datetime.now(TZ)
    return {
        "repo": url,
        "ref": ref,
        "head": git(repo, "rev-parse", ref).strip(),
        "head_date": head_date.isoformat(timespec="minutes"),
        "last_commit": prs[-1]["sha"] if prs else None,
        "since": since.isoformat(),
        "until": until.isoformat(),
        # the window is still open: the month is not over yet
        "preliminary": until > now,
        "generated_at": now.isoformat(timespec="minutes"),
        "pom_version": pom_version.group(1) if pom_version else None,
        "prs": prs,
    }


NOREPLY_RE = re.compile(r"^(?:\d+\+)?(?P<login>[A-Za-z0-9-]+)@users\.noreply\.github\.com$", re.I)
TRAILER_RE = re.compile(r"^\s*(co-authored-by|signed-off-by|reviewed-by|acked-by|reported-by|tested-by|"
                        r"suggested-by|helped-by):.*$\n?", re.I | re.M)
EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")


def privatize(data: dict, meta: dict | None) -> dict:
    """Show contributors by GitHub handle only and drop names and e-mails of commit metadata.

    The handle comes from the API metadata (fetch_metadata.py) or, failing that,
    from a GitHub noreply address. Bots keep their name, e.g. dependabot[bot].
    """
    logins = {k: v["login"] for k, v in ((meta or {}).get("prs") or {}).items()}
    for pr in data["prs"]:
        m = NOREPLY_RE.match(pr.pop("author_email", "") or "")
        name = pr.pop("author", "")
        pr["author"] = (logins.get(str(pr["number"])) or (name if pr["is_bot"] else None)
                        or (m["login"] if m else None) or "unknown")
        pr.pop("co_authors", None)
        pr["body"] = EMAIL_RE.sub("[e-mail]", TRAILER_RE.sub("", pr.get("body", ""))).strip()
    if meta and meta.get("open_prs") is not None:
        data["open_prs"] = meta["open_prs"]
    data["metadata_fetched_at"] = (meta or {}).get("fetched_at")
    return data


def public_copy(data: dict) -> dict:
    """The data file published with a report: no commit bodies."""
    return {**data, "prs": [{k: v for k, v in pr.items() if k != "body"} for pr in data["prs"]]}


def parse_day(s: str) -> datetime:
    d = datetime.fromisoformat(s)
    return d if d.tzinfo else d.replace(tzinfo=TZ)


def month_window(month: str) -> tuple[datetime, datetime]:
    """'2026-10' -> [2026-10-01, 2026-11-01) in Europe/Berlin."""
    y, m = (int(x) for x in month.split("-"))
    start = datetime(y, m, 1, tzinfo=TZ)
    end = datetime(y + (m == 12), m % 12 + 1, 1, tzinfo=TZ)
    return start, end


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--repo", required=True, help="path to a clone of matsim-libs")
    ap.add_argument("--ref", default="origin/main")
    ap.add_argument("--month", help="calendar month, e.g. 2026-10 (sets --since/--until)")
    ap.add_argument("--since", help="start (inclusive), e.g. 2026-12-01 (Europe/Berlin)")
    ap.add_argument("--until", help="end (exclusive), e.g. 2027-01-01 (Europe/Berlin)")
    ap.add_argument("--url", default="https://github.com/matsim-org/matsim-libs")
    ap.add_argument("--metadata", help="metadata/<YYYY-MM>.json from fetch_metadata.py (GitHub handles, open PRs)")
    ap.add_argument("--out", required=True, help="full data incl. commit bodies (for the assessment step)")
    ap.add_argument("--public-out", help="data file to publish with the report (no commit bodies)")
    a = ap.parse_args(argv)
    if a.month:
        since, until = month_window(a.month)
    elif a.since and a.until:
        since, until = parse_day(a.since), parse_day(a.until)
    else:
        ap.error("give --month or both --since and --until")
    meta = None
    if a.metadata and os.path.exists(a.metadata):
        meta = json.loads(open(a.metadata, encoding="utf-8").read())
    elif a.metadata:
        print(f"warning: {a.metadata} not found, handles fall back to noreply addresses", file=sys.stderr)
    data = privatize(collect(a.repo, a.ref, since, until, a.url), meta)
    unknown = [p["number"] for p in data["prs"] if p["author"] == "unknown"]
    if unknown:
        print(f"warning: no GitHub handle for PRs {unknown}", file=sys.stderr)
    for path, content in ((a.out, data), (a.public_out, public_copy(data) if a.public_out else None)):
        if path:
            os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                json.dump(content, fh, ensure_ascii=False, indent=1)
    print(f"{len(data['prs'])} PRs -> {a.out}" + (f", {a.public_out}" if a.public_out else ""), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
