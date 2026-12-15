#!/usr/bin/env python3
"""Render the compact quarterly digest from three monthly reports.

Inputs (per month of the quarter)
  reports/<YYYY-MM>/data.json      facts, written by collect.py
  assessments/<YYYY-MM>.json       judgements and texts of the monthly report
and for the quarter
  assessments/<YYYY>-Q<n>.json     highlights, one line per breaking change, a few notable changes

Outputs: reports/<YYYY>-Q<n>/matsim-libs-digest-<YYYY>-Q<n>.{pdf,md} and meta.json

The quarterly report is a summary. All PRs, with every judgement, are in the
monthly reports it links to.
"""
from __future__ import annotations

import argparse
import html
import io
import json
import sys
from collections import defaultdict
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.platypus import (CondPageBreak, Frame, KeepTogether, PageTemplate, Paragraph, Spacer, Table,
                                TableStyle)

import render as R

ROOT = Path(__file__).resolve().parent.parent
BERLIN = ZoneInfo("Europe/Berlin")
DEFAULT_SITE = "https://github.com/vizsim-lab/matsim-changelog"
TOP_AREAS = 10
ACTION = R.style("action", fontSize=8.3, leading=11.6, leftIndent=11, bulletIndent=1, spaceAfter=2.6)


# ---------------------------------------------------------------- data
def quarter_months(quarter: str) -> list[str]:
    year, q = quarter.split("-Q")
    first = 3 * (int(q) - 1) + 1
    return [f"{year}-{m:02d}" for m in range(first, first + 3)]


def month_name(month: str, fmt: str = "%B") -> str:
    return datetime.strptime(month + "-01", "%Y-%m-%d").strftime(fmt)


def load(quarter: str) -> tuple[list[dict], dict]:
    """Months of the quarter that have a report. Trailing months may be missing (quarter in progress)."""
    months, missing = [], []
    for m in quarter_months(quarter):
        data_file = ROOT / "reports" / m / "data.json"
        if not data_file.exists():
            missing.append(m)
            continue
        if missing:
            raise SystemExit(f"missing reports/{missing[0]}/data.json: create the monthly report first")
        data = json.loads(data_file.read_text(encoding="utf-8"))
        a_file = ROOT / "assessments" / f"{m}.json"
        a = json.loads(a_file.read_text(encoding="utf-8")) if a_file.exists() else {}
        prs = R.enrich(data, a)
        for p in prs:
            p["month"] = m
        months.append({"month": m, "data": data, "a": a, "prs": prs, "s": R.stats(prs)})
    if not months:
        raise SystemExit(f"no monthly report for {quarter} yet")
    q_file = ROOT / "assessments" / f"{quarter}.json"
    qa = json.loads(q_file.read_text(encoding="utf-8")) if q_file.exists() else {}
    return months, qa


def check(months: list[dict], qa: dict, strict: bool) -> list[str]:
    """Every breaking or possibly breaking PR needs a line in the quarterly assessment."""
    prs = {p["number"]: p for m in months for p in m["prs"]}
    problems = []
    lines = {int(k): v for k, v in qa.get("breaking", {}).items()}
    for n, p in prs.items():
        if p["j"]["breaking"] in ("yes", "possible") and n not in lines:
            problems.append(f"#{n} is {p['j']['breaking']} breaking but has no line in 'breaking'")
    for n in lines:
        if n not in prs:
            problems.append(f"#{n} in 'breaking' is not merged in this quarter")
        elif prs[n]["j"]["breaking"] == "no":
            problems.append(f"#{n} in 'breaking' is not breaking in the monthly assessment")
    for k in qa.get("notable", {}):
        if int(k) not in prs:
            problems.append(f"#{k} in 'notable' is not merged in this quarter")
        elif prs[int(k)]["j"]["impact"] == "low" or prs[int(k)]["j"]["breaking"] != "no":
            problems.append(f"#{k} in 'notable' must have impact medium or high and no breaking verdict")
    if strict and problems:
        raise SystemExit("quarterly assessment incomplete:\n  " + "\n  ".join(problems))
    return problems


def quarter_info(quarter: str, months: list[dict], site: str) -> dict:
    year, q = quarter.split("-Q")
    all_months = quarter_months(quarter)
    last = months[-1]["data"]
    generated = max(m["data"]["generated_at"] for m in months)
    preliminary = bool(last.get("preliminary")) or len(months) < len(all_months)
    if last.get("preliminary"):  # covered up to the time of the preliminary run
        covered = R.long_date(last["generated_at"], with_time=True)
    else:  # covered up to the end of the last reported month
        covered = R.long_date((datetime.fromisoformat(last["until"]) - timedelta(days=1)).isoformat())
    return {
        "quarter": quarter, "label": f"Q{q} {year}", "all_months": all_months,
        "span": f"{month_name(all_months[0])} – {month_name(all_months[-1])} {year}",
        "repo": last["repo"], "last_commit": last.get("last_commit") or last["head"],
        "since": months[0]["data"]["since"], "until": last["until"],
        "preliminary": preliminary, "covered": covered,
        "generated_at": generated, "site": site.rstrip("/"),
    }


def report_url(info: dict, month: str, ext: str) -> str:
    return f"{info['site']}/blob/main/reports/{month}/matsim-libs-digest-{month}.{ext}"


# ---------------------------------------------------------------- PDF sections
def months_table(months: list[dict], info: dict) -> Table:
    heads = ["Month", "PRs", "Contributors", "Lines +/−", "Breaking (flagged)", "Possible", "Monthly report"]
    right = {"PRs", "Contributors", "Lines +/−", "Breaking (flagged)", "Possible"}
    rows = [[Paragraph(h, R.ST["th_r"] if h in right else R.ST["th"]) for h in heads]]
    reported = {m["month"] for m in months}
    for name in info["all_months"]:
        if name not in reported:
            dash = '<font color="#5c5c5c">–</font>'
            rows.append([Paragraph(f'<b>{month_name(name)}</b> <font size="6.8" color="#5c5c5c">no report yet</font>',
                                   R.ST["td"])] + [Paragraph(dash, R.ST["td_r"]) for _ in range(5)]
                        + [Paragraph(dash, R.ST["td"])])
    for m in months:
        s = m["s"]
        label = f"<b>{month_name(m['month'])}</b>"
        if m["data"].get("preliminary"):
            label += ' <font size="6.8" color="#5c5c5c">preliminary</font>'
        nb, nf, npos = len(s["breaking"]), len(s["breaking_flagged"]), len(s["possible"])
        rows.append([
            Paragraph(label, R.ST["td"]), Paragraph(R.num(s["n"]), R.ST["td_r"]),
            Paragraph(R.num(len(s["authors"])), R.ST["td_r"]),
            Paragraph(f'<font color="{R.PLUS}">+{R.num(s["added"])}</font>  '
                      f'<font color="{R.MINUS}">−{R.num(s["deleted"])}</font>', R.ST["td_r"]),
            Paragraph(f"{nb} ({nf})" if nb else '<font color="#5c5c5c">–</font>', R.ST["td_r"]),
            Paragraph(str(npos) if npos else '<font color="#5c5c5c">–</font>', R.ST["td_r"]),
            Paragraph(f'<a href="{report_url(info, m["month"], "pdf")}" color="{R.LINK}">PDF</a> · '
                      f'<a href="{report_url(info, m["month"], "md")}" color="{R.LINK}">Markdown</a>', R.ST["td"]),
        ])
    order = {name: i for i, name in enumerate(info["all_months"])}
    head, body = rows[:1], rows[1:]
    keys = [n for n in info["all_months"] if n not in reported] + [m["month"] for m in months]
    rows = head + [r for _, r in sorted(zip(keys, body), key=lambda kr: order[kr[0]])]
    widths = [42 * mm, 13 * mm, 21 * mm, 33 * mm, 27 * mm, 16 * mm, 0]
    widths[-1] = R.CONTENT_W - sum(widths[:-1])
    t = Table(rows, colWidths=widths)
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, 0), 0.6, R.TEXT2),
        ("LINEBELOW", (0, 1), (-1, -1), 0.35, R.RULE), ("TOPPADDING", (0, 0), (-1, -1), 3.2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.4), ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3), ("LEFTPADDING", (-1, 0), (-1, -1), 10)]))
    return t


def preliminary_banner(info: dict) -> Table:
    pill = R.Badge("PRELIMINARY", colors.HexColor(R.WARNING), R.TEXT, width=24 * mm, size=7.4)
    text = Paragraph(f"Quarter in progress: this report covers merges up to {info['covered']}. The final quarterly "
                     "report follows after the end of the quarter.", R.ST["banner"])
    t = Table([[pill, text]], colWidths=[27 * mm, R.CONTENT_W - 27 * mm])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                           ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#fff7e3")),
                           ("LEFTPADDING", (0, 0), (-1, -1), 6), ("TOPPADDING", (0, 0), (-1, -1), 5),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
    return t


def pr_cell(p: dict) -> Paragraph:
    return Paragraph(f'<a href="{p["url"]}" color="{R.LINK}">#{p["number"]}</a>', R.ST["td"])


def breaking_table(prs: list[dict], lines: dict, repo: str) -> Table:
    heads = ["PR", "Month", "Area", "Breaking", "What changes", "Affects"]
    rows = [[Paragraph(h, R.ST["th"]) for h in heads]]
    cmds = [("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, 0), 0.6, R.TEXT2),
            ("TOPPADDING", (0, 0), (-1, -1), 3.2), ("BOTTOMPADDING", (0, 0), (-1, -1), 3.4),
            ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3)]
    order = {"yes": 0, "possible": 1}
    for p in sorted(prs, key=lambda p: (order[p["j"]["breaking"]], p["merged_at"])):
        r = len(rows)
        rows.append([pr_cell(p), Paragraph(month_name(p["month"], "%b"), R.ST["td"]),
                     Paragraph(html.escape(p["area"]), R.ST["td"]),
                     Paragraph(R.breaking_markup(p), R.ST["td"]),
                     Paragraph(R.rich(lines.get(p["number"]) or html.escape(p["description"]), repo, 7.3), R.ST["td"]),
                     Paragraph(" · ".join(html.escape(x) for x in p["j"].get("affects", [])) or
                               '<font color="#5c5c5c">–</font>', R.ST["td_s"])])
        cmds.append(("LINEBELOW", (0, r), (-1, r), 0.35, R.RULE))
        if p["j"]["breaking"] == "yes":
            cmds.append(("LINEBEFORE", (0, r), (0, r), 1.6, colors.HexColor(R.CRITICAL)))
    widths = [13 * mm, 11 * mm, 27 * mm, 19 * mm, 0, 22 * mm]
    widths[4] = R.CONTENT_W - sum(widths)
    t = Table(rows, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle(cmds))
    return t


def notable_table(prs: list[dict], lines: dict, repo: str) -> Table:
    heads = ["PR", "Month", "Area", "Impact", "What changes"]
    rows = [[Paragraph(h, R.ST["th"]) for h in heads]]
    for p in sorted(prs, key=lambda p: (R.IMPACT_ORDER[p["j"]["impact"]], p["merged_at"])):
        bg, fg = R.IMPACT_STYLE[p["j"]["impact"]]
        rows.append([pr_cell(p), Paragraph(month_name(p["month"], "%b"), R.ST["td"]),
                     Paragraph(html.escape(p["area"]), R.ST["td"]), R.Badge(p["j"]["impact"].capitalize(), bg, fg),
                     Paragraph(R.rich(lines[p["number"]], repo, 7.3), R.ST["td"])])
    widths = [13 * mm, 11 * mm, 27 * mm, 19 * mm, 0]
    widths[-1] = R.CONTENT_W - sum(widths)
    t = Table(rows, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, 0), 0.6, R.TEXT2),
        ("LINEBELOW", (0, 1), (-1, -1), 0.35, R.RULE), ("TOPPADDING", (0, 0), (-1, -1), 3.2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.4), ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3)]))
    return t


def area_rows(prs: list[dict]) -> list[tuple[str, list[dict], str]]:
    """Areas by PR count; beyond the first TOP_AREAS they are folded into one row."""
    groups: dict[str, list[dict]] = defaultdict(list)
    for p in prs:
        groups[p["area"]].append(p)
    ranked = sorted(groups.items(), key=lambda kv: (-len(kv[1]), R.area_sort_key(kv[0])))
    rows = [(area, items, "contrib" if items[0]["area_kind"] == "contrib" else "") for area, items in ranked[:TOP_AREAS]]
    rest = ranked[TOP_AREAS:]
    if rest:
        rows.append((f"{len(rest)} other areas", [p for _, items in rest for p in items], "rest"))
    return rows


def area_table(prs: list[dict]) -> Table:
    rows_data = area_rows(prs)
    max_n = max(len(items) for _, items, kind in rows_data if kind != "rest")
    bar_w = 38 * mm
    rows = [[Paragraph("Area", R.ST["th"]), Paragraph("PRs", R.ST["th_r"]), "", Paragraph("Lines +/−", R.ST["th_r"]),
             Paragraph("Breaking", R.ST["th"]), Paragraph("Highest impact", R.ST["th"])]]
    for area, items, kind in rows_data:
        if kind == "rest":
            label = f'<font color="#5c5c5c">{html.escape(area)}</font>'
        else:
            label = f"<b>{html.escape(area)}</b>" + (f' <font size="6.8" color="#5c5c5c">{kind}</font>' if kind else "")
        a, d = sum(p["added"] for p in items), sum(p["deleted"] for p in items)
        nb = sum(1 for p in items if p["j"]["breaking"] == "yes")
        npos = sum(1 for p in items if p["j"]["breaking"] == "possible")
        br = ([f"{R.dot(R.CRITICAL)} {nb}"] if nb else []) + ([f"{R.dot(R.SERIOUS)} {npos}"] if npos else [])
        top = min((p["j"]["impact"] for p in items), key=lambda x: R.IMPACT_ORDER[x])
        bg, fg = R.IMPACT_STYLE[top]
        rows.append([Paragraph(label, R.ST["td"]), Paragraph(str(len(items)), R.ST["td_r"]),
                     R.Bar(len(items) / max_n, bar_w) if kind != "rest" else "",
                     Paragraph(f'<font color="{R.PLUS}">+{R.num(a)}</font>  <font color="{R.MINUS}">−{R.num(d)}</font>',
                               R.ST["td_r"]),
                     Paragraph("  ".join(br) if br else '<font color="#5c5c5c">–</font>', R.ST["td"]),
                     R.Badge(top.capitalize(), bg, fg)])
    widths = [48 * mm, 10 * mm, bar_w + 4 * mm, 32 * mm, 20 * mm, 0]
    widths[-1] = R.CONTENT_W - sum(widths[:-1])
    t = Table(rows, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LINEBELOW", (0, 0), (-1, 0), 0.6, R.TEXT2),
        ("LINEBELOW", (0, 1), (-1, -1), 0.35, R.RULE), ("TOPPADDING", (0, 0), (-1, -1), 3.2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.2), ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3), ("LEFTPADDING", (2, 1), (2, -1), 8)]))
    return t


def actions(months: list[dict]) -> list[tuple[str, dict]]:
    return [(m["month"], t) for m in months for t in m["a"].get("topics", []) if t.get("action")]


def majors(months: list[dict]) -> tuple[list[dict], list[dict]]:
    """Major updates: Maven libraries (one entry per PR, group and version step) and GitHub Actions (latest)."""
    libs: dict[tuple, dict] = {}
    actions_: dict[str, dict] = {}
    for m in months:
        for p in m["prs"]:
            for d in p["dependencies"]:
                if not d["major"]:
                    continue
                if ":" in d["name"]:
                    group, artifact = d["name"].split(":", 1)
                    e = libs.setdefault((p["number"], group, d["from"], d["to"]),
                                        {"group": group, "artifacts": [], "from": d["from"], "to": d["to"], "pr": p})
                    e["artifacts"].append(artifact)
                else:
                    actions_[d["name"]] = {"name": d["name"], "to": d["to"], "pr": p}
    return list(libs.values()), sorted(actions_.values(), key=lambda e: e["name"])


def lib_name(e: dict) -> str:
    return f'{e["group"]}:{", ".join(e["artifacts"])}'


def method_points(info: dict, qa: dict, months: list[dict]) -> list[str]:
    names = ", ".join(month_name(m["month"]) for m in months).rsplit(", ", 1)
    names = " and ".join(names)
    pts = [
        f"<b>Source:</b> the monthly digests for {names}, which list every merged pull request with area, type, "
        "impact, breaking status and changed lines, and explain the legend in full. Lines include tests.",
        "<b>Breaking:</b> <i>Yes · flagged</i> = marked in the PR title or description. <i>Yes · not flagged</i> = "
        "found in the review (removed or renamed API, config parameters, command options or outputs). "
        "<i>Possible</i> = only special setups, or new, internal, DSim or rarely used parts. <b>Impact:</b> "
        "<i>High</i> = most users or runs, <i>Medium</i> = users of one feature or contrib, <i>Low</i> = everything else.",
        "<b>People:</b> contributors are counted by GitHub handle; names and e-mail addresses are not used.",
    ]
    by = qa.get("assessed_by") or next((m["a"].get("assessed_by") for m in months if m["a"].get("assessed_by")), None)
    if by:
        pts.append(f"<b>Assessments and texts:</b> {html.escape(by)}. Generated automatically; check the linked PR "
                   "before relying on a statement.")
    if info["preliminary"]:
        pts.append("<b>Preliminary:</b> the quarter is not over yet. The final report replaces this one.")
    return pts


def make_story(info: dict, months: list[dict], qa: dict) -> list:
    repo = info["repo"]
    prs = [p for m in months for p in m["prs"]]
    s = R.stats(prs)
    lines = {int(k): v for k, v in qa.get("breaking", {}).items()}
    notable_lines = {int(k): v for k, v in qa.get("notable", {}).items()}
    meta = (f'<a href="{repo}" color="{R.LINK}">{repo.replace("https://", "")}</a> · '
            f'<font name="Mono" size="7.8">main</font> up to <font name="Mono" size="7.8">{info["last_commit"][:7]}</font>')
    meta += (f" · as of {R.long_date(info['generated_at'], with_time=True)}" if info["preliminary"]
             else f" · generated {R.long_date(info['generated_at'])}")
    story: list = [Paragraph("MATSIM-LIBS · QUARTERLY CHANGE DIGEST", R.ST["overline"]),
                   Paragraph(f'{html.escape(info["label"])} <font name="Fira-Lt" size="15" color="#5c5c5c">'
                             f'{html.escape(info["span"])}</font>', R.ST["title"]),
                   Paragraph(meta, R.ST["meta"]), Spacer(1, 8)]
    if info["preliminary"]:
        story += [preliminary_banner(info), Spacer(1, 8)]
    story += [R.kpi_tiles(s), Spacer(1, 10), months_table(months, info), Spacer(1, 10)]
    if qa.get("highlights"):
        story.append(Paragraph("Highlights of the quarter", R.ST["h1"]))
        story += [Paragraph(R.rich(t, repo, 8.5), R.ST["bullet"], bulletText="•") for t in qa["highlights"]]
    breaking = [p for p in prs if p["j"]["breaking"] in ("yes", "possible")]
    if breaking:
        nb = sum(1 for p in breaking if p["j"]["breaking"] == "yes")
        story += [CondPageBreak(60 * mm), Paragraph("Breaking changes", R.ST["h1"]),
                  Paragraph(f"{nb} breaking and {len(breaking) - nb} possibly breaking changes, breaking first, then by "
                            "merge date. Details and what to do are in the monthly reports.", R.ST["small"]),
                  Spacer(1, 4), breaking_table(breaking, lines, repo)]
    notable = [p for p in prs if p["number"] in notable_lines and p["j"]["breaking"] == "no"]
    if notable:
        story += [CondPageBreak(50 * mm), Paragraph("Further notable changes", R.ST["h1"]),
                  Paragraph("A selection of changes without breaking effect, by impact and merge date.", R.ST["small"]),
                  Spacer(1, 4), notable_table(notable, notable_lines, repo)]
    acts = actions(months)
    if acts:
        story += [CondPageBreak(45 * mm), Paragraph("What to do", R.ST["h1"]),
                  Paragraph("The action items of the monthly reports.", R.ST["small"]), Spacer(1, 3)]
        story += [Paragraph(f"<b>{month_name(m, '%b')} · {html.escape(t['title'])}:</b> " + R.rich(t["action"], repo, 7.6),
                            ACTION, bulletText="•") for m, t in acts]
    story += [CondPageBreak(70 * mm), KeepTogether([Paragraph("Activity by area", R.ST["h1"]), area_table(prs)]),
              Spacer(1, 4),
              Paragraph(f"Area = module with the most changed production-code lines. The {TOP_AREAS} areas with the "
                        "most PRs are shown. Dots: breaking (red: yes, orange: possible).", R.ST["small"])]
    libs, acts_ = majors(months)
    if libs or acts_:
        def link(p: dict) -> str:
            return f'<a href="{p["url"]}" color="{R.LINK}">#{p["number"]}</a>, {month_name(p["month"], "%b")}'
        items = [f'<font name="Mono" size="7.4">{html.escape(lib_name(e))}</font> {html.escape(e["from"])} → '
                 f'{html.escape(e["to"])} ({link(e["pr"])})' for e in libs]
        if acts_:
            items.append("GitHub Actions (CI only): " + ", ".join(
                f'<font name="Mono" size="7.4">{html.escape(e["name"])}</font> → {html.escape(e["to"])} '
                f'({link(e["pr"])})' for e in acts_))
        story += [CondPageBreak(30 * mm), Paragraph("Dependencies: major updates", R.ST["h2s"])]
        story += [Paragraph(x, R.ST["item"], bulletText="•") for x in items]
    story.append(KeepTogether([Paragraph("Method and legend", R.ST["h2s"])]
                              + [Paragraph(x, R.ST["method"], bulletText="•") for x in method_points(info, qa, months)]))
    return story


def build_pdf(info: dict, months: list[dict], qa: dict, path: str) -> None:
    R.register_fonts()
    status = " (preliminary)" if info["preliminary"] else ""
    footer = f"matsim-libs · quarterly change digest · {info['label']}{status}"
    total = None
    for target in (io.BytesIO(), path):  # pass 1 counts pages, pass 2 writes the file
        doc = R.DigestDoc(target, pagesize=A4, leftMargin=R.MARGIN_X, rightMargin=R.MARGIN_X, topMargin=R.MARGIN_TOP,
                          bottomMargin=R.MARGIN_BOTTOM, title=f"matsim-libs change digest – {info['label']}{status}",
                          author="matsim-digest", subject=f"Merged pull requests in {info['repo']}, {info['span']}",
                          creator="matsim-digest (ReportLab)")
        frame = Frame(R.MARGIN_X, R.MARGIN_BOTTOM, R.CONTENT_W, R.PAGE_H - R.MARGIN_TOP - R.MARGIN_BOTTOM, id="f",
                      leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        doc.addPageTemplates([PageTemplate(id="p", frames=[frame], onPage=R.footer_painter(footer, total))])
        doc.build(make_story(info, months, qa))
        total = doc.page


# ---------------------------------------------------------------- Markdown & meta
def build_md(info: dict, months: list[dict], qa: dict) -> str:
    repo = info["repo"]
    prs = [p for m in months for p in m["prs"]]
    s = R.stats(prs)
    lines = {int(k): v for k, v in qa.get("breaking", {}).items()}
    notable_lines = {int(k): v for k, v in qa.get("notable", {}).items()}
    L = [f"# matsim-libs change digest: {info['label']} ({info['span']})"
         + (" (preliminary)" if info["preliminary"] else ""), ""]
    if info["preliminary"]:
        L += [f"> **Preliminary.** Quarter in progress: this report covers merges up to {info['covered']}. "
              "The final report follows after the quarter ends.", ""]
    L += [f"`main` up to `{info['last_commit'][:7]}` · generated {R.long_date(info['generated_at'])}", "",
          f"**{s['n']}** merged PRs · **{len(s['authors'])}** contributors · "
          f"**+{R.num(s['added'])} / −{R.num(s['deleted'])}** lines · "
          f"**{len(s['breaking'])}** breaking changes ({len(s['breaking_flagged'])} flagged), "
          f"**{len(s['possible'])}** possibly breaking", "",
          "| Month | PRs | Contributors | Lines +/− | Breaking (flagged) | Possible | Monthly report |",
          "|---|---:|---:|---:|---:|---:|---|"]
    by_month = {m["month"]: m for m in months}
    for name in info["all_months"]:
        if name not in by_month:
            L.append(f"| {month_name(name)} (no report yet) | – | – | – | – | – | – |")
            continue
        m = by_month[name]
        ms = m["s"]
        label = month_name(m["month"]) + (" (preliminary)" if m["data"].get("preliminary") else "")
        L.append(f"| {label} | {ms['n']} | {len(ms['authors'])} | +{R.num(ms['added'])} / −{R.num(ms['deleted'])} | "
                 f"{len(ms['breaking'])} ({len(ms['breaking_flagged'])}) | {len(ms['possible'])} | "
                 f"[PDF](../{m['month']}/matsim-libs-digest-{m['month']}.pdf) · "
                 f"[Markdown](../{m['month']}/matsim-libs-digest-{m['month']}.md) |")
    L.append("")
    if qa.get("highlights"):
        L += ["## Highlights of the quarter", ""] + [f"- {R.md(t, repo)}" for t in qa["highlights"]] + [""]
    breaking = [p for p in prs if p["j"]["breaking"] in ("yes", "possible")]
    if breaking:
        L += ["## Breaking changes", "", "| PR | Month | Area | Breaking | What changes | Affects |",
              "|---|---|---|---|---|---|"]
        order = {"yes": 0, "possible": 1}
        for p in sorted(breaking, key=lambda p: (order[p["j"]["breaking"]], p["merged_at"])):
            br = ("**Yes**" + (" (flagged)" if p["breaking_marker"] else " (not flagged)")
                  if p["j"]["breaking"] == "yes" else "Possible")
            text = R.md(lines.get(p["number"]) or p["description"], repo).replace("|", "\\|")
            L.append(f"| [#{p['number']}]({p['url']}) | {month_name(p['month'], '%b')} | {p['area']} | {br} | {text} | "
                     f"{', '.join(p['j'].get('affects', [])) or '–'} |")
        L.append("")
    notable = [p for p in prs if p["number"] in notable_lines and p["j"]["breaking"] == "no"]
    if notable:
        L += ["## Further notable changes", "", "| PR | Month | Area | Impact | What changes |", "|---|---|---|---|---|"]
        for p in sorted(notable, key=lambda p: (R.IMPACT_ORDER[p["j"]["impact"]], p["merged_at"])):
            text = R.md(notable_lines[p["number"]], repo).replace("|", "\\|")
            L.append(f"| [#{p['number']}]({p['url']}) | {month_name(p['month'], '%b')} | {p['area']} | "
                     f"{p['j']['impact'].capitalize()} | {text} |")
        L.append("")
    acts = actions(months)
    if acts:
        L += ["## What to do", ""] + [f"- **{month_name(m, '%b')} · {t['title']}:** {R.md(t['action'], repo)}"
                                      for m, t in acts] + [""]
    L += ["## Activity by area", "", "| Area | PRs | Lines +/− | Breaking | Possible |", "|---|---:|---:|---:|---:|"]
    for area, items, kind in area_rows(prs):
        a, d = sum(p["added"] for p in items), sum(p["deleted"] for p in items)
        nb = sum(1 for p in items if p["j"]["breaking"] == "yes")
        npos = sum(1 for p in items if p["j"]["breaking"] == "possible")
        L.append(f"| {area} | {len(items)} | +{R.num(a)} / −{R.num(d)} | {nb or '–'} | {npos or '–'} |")
    L.append("")
    libs, acts_ = majors(months)
    if libs or acts_:
        def link(p: dict) -> str:
            return f"[#{p['number']}]({p['url']}), {month_name(p['month'], '%b')}"
        L += ["## Dependencies: major updates", ""]
        L += [f"- `{lib_name(e)}` {e['from']} → {e['to']} ({link(e['pr'])})" for e in libs]
        if acts_:
            L.append("- GitHub Actions (CI only): " + ", ".join(f"`{e['name']}` → {e['to']} ({link(e['pr'])})"
                                                           for e in acts_))
        L.append("")
    return "\n".join(L)


def build_meta(info: dict, months: list[dict]) -> dict:
    prs = [p for m in months for p in m["prs"]]
    s = R.stats(prs)
    return {"period": info["label"], "span": info["span"], "months": [m["month"] for m in months],
            "since": info["since"], "until": info["until"], "preliminary": info["preliminary"],
            "generated_at": info["generated_at"], "prs": s["n"], "contributors": len(s["authors"]),
            "added": s["added"], "deleted": s["deleted"], "breaking": len(s["breaking"]),
            "breaking_flagged": len(s["breaking_flagged"]), "possible": len(s["possible"])}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("quarter", help="e.g. 2026-Q1")
    ap.add_argument("--site", default=DEFAULT_SITE, help="repository with the reports, for links to monthly reports")
    ap.add_argument("--check", action="store_true", help="only check the quarterly assessment")
    ap.add_argument("--lenient", action="store_true", help="render even if breaking PRs lack a line (uses PR titles)")
    args = ap.parse_args(argv)
    months, qa = load(args.quarter)
    problems = check(months, qa, strict=not (args.lenient or args.check))
    if args.check:
        print("\n".join(problems) or "ok")
        return 1 if problems else 0
    for p in problems:
        print("warning:", p, file=sys.stderr)
    info = quarter_info(args.quarter, months, args.site)
    out = ROOT / "reports" / args.quarter
    out.mkdir(parents=True, exist_ok=True)
    base = out / f"matsim-libs-digest-{args.quarter}"
    build_pdf(info, months, qa, str(base) + ".pdf")
    Path(str(base) + ".md").write_text(build_md(info, months, qa), encoding="utf-8")
    (out / "meta.json").write_text(json.dumps(build_meta(info, months), indent=1), encoding="utf-8")
    print(f"{args.quarter}: {sum(m['s']['n'] for m in months)} PRs -> {base.relative_to(ROOT)}.pdf")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
