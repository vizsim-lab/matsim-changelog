#!/usr/bin/env python3
"""Render the matsim-libs change digest as PDF (ReportLab) and Markdown.

Inputs
  --data        JSON written by collect.py (facts: PRs, files, lines, signals)
  --assessment  optional JSON with judgements (impact, breaking, affected parts,
                texts), written by the LLM step or by hand. PRs without one get a
                heuristic judgement, so the job also runs without an LLM.
Outputs
  --pdf, --md, --meta (small JSON for the report index)
"""
from __future__ import annotations

import argparse
import html
import io
import json
import re
from collections import defaultdict
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

from reportlab.lib import colors
from reportlab.lib.enums import TA_RIGHT
from reportlab.lib.fonts import addMapping
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas as rl_canvas
from reportlab.platypus import (BaseDocTemplate, CondPageBreak, Flowable, Frame, KeepTogether,
                                PageBreak, PageTemplate, Paragraph, Spacer, Table, TableStyle)

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "fonts"

# ---------------------------------------------------------------- palette
# Reference data-viz palette: blue as the single series hue, an ordinal blue
# ramp for impact, reserved status colours (always with a label) for breaking.
TEXT = colors.HexColor("#191919")
TEXT2 = colors.HexColor("#5c5c5c")
RULE = colors.HexColor("#e2e2e2")
SURFACE = colors.HexColor("#f4f5f7")
SERIES = colors.HexColor("#257de0")
LINK = "#1b64be"
PLUS, MINUS = "#006c10", "#b3261e"
CRITICAL, SERIOUS, WARNING = "#dc3c3d", "#f18a59", "#fbb315"
IMPACT_STYLE = {
    "high": (colors.HexColor("#1757ac"), colors.white),
    "medium": (colors.HexColor("#9dc8f7"), colors.HexColor("#0e3d7e")),
    "low": (colors.HexColor("#e3eefb"), colors.HexColor("#2b4a73")),
}
IMPACT_ORDER = {"high": 0, "medium": 1, "low": 2}
# assessments written in German use these values
NORMALIZE = {"hoch": "high", "mittel": "medium", "niedrig": "low", "ja": "yes", "möglich": "possible",
             "nein": "no", "Ergebnisse": "Results"}
TYPE_LABELS = {"feat": "Feature", "fix": "Fix", "perf": "Performance", "refactor": "Refactoring",
               "test": "Tests", "docs": "Docs", "build": "Build", "ci": "CI", "chore": "Chore",
               "maintenance": "Maintenance", "revert": "Revert", "style": "Style"}
INFRA_AREAS = {"build", "ci"}
# widely used libraries worth naming even for minor updates (one entry per group)
NOTABLE_GROUPS = ("com.fasterxml.jackson", "com.google.guava", "org.geotools", "com.google.protobuf", "io.grpc",
                  "software.amazon.awssdk", "org.apache.commons", "com.uber", "org.hibernate.validator")

PAGE_W, PAGE_H = A4
MARGIN_X, MARGIN_TOP, MARGIN_BOTTOM = 16 * mm, 15 * mm, 18 * mm
CONTENT_W = PAGE_W - 2 * MARGIN_X


# ---------------------------------------------------------------- helpers
def num(n: int) -> str:
    return f"{n:,}"


def short_date(iso: str) -> str:
    d = datetime.fromisoformat(iso)
    return f"{d:%b} {d.day}"


def long_date(iso: str, with_time: bool = False) -> str:
    d = datetime.fromisoformat(iso).astimezone(ZoneInfo("Europe/Berlin"))
    s = f"{d:%b} {d.day}, {d.year}"
    return s + (f", {d:%H:%M} {d.tzname() or ''}".rstrip() if with_time else "")


def period_label(data: dict, a: dict) -> str:
    if a.get("period_label"):
        return a["period_label"]
    since = datetime.fromisoformat(data["since"])
    last = datetime.fromisoformat(data["until"]) - timedelta(days=1)
    if since.day == 1 and (last + timedelta(days=1)).day == 1 and since.month == last.month:
        return f"{since:%B %Y}"
    return f"{long_date(data['since'])} – {long_date(last.isoformat())}"


PR_RE = re.compile(r"(?<![\w/&])#(\d{3,6})\b")


def rich(text: str | None, repo: str, size: float | None = None) -> str:
    """Mini-markup -> ReportLab paragraph markup: **bold**, `code`, #1234 links."""
    s = html.escape(text or "", quote=False)
    s = PR_RE.sub(lambda m: f'<a href="{repo}/pull/{m.group(1)}" color="{LINK}">#{m.group(1)}</a>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    size_attr = f' size="{size:.1f}"' if size else ""
    return re.sub(r"`([^`]+)`", lambda m: f'<font name="Mono"{size_attr}>{m.group(1)}</font>', s)


def md(text: str | None, repo: str) -> str:
    return PR_RE.sub(lambda m: f"[#{m.group(1)}]({repo}/pull/{m.group(1)})", text or "")


def code_lines(pr: dict) -> tuple[int, int]:
    a = sum(v["added"] for k, v in pr["by_kind"].items() if k in ("main", "resources"))
    d = sum(v["deleted"] for k, v in pr["by_kind"].items() if k in ("main", "resources"))
    return a, d


def primary_area(pr: dict) -> str:
    if not pr["files"] or all(f["area"] in INFRA_AREAS or f["kind"] == "build" for f in pr["files"]):
        return "Build & CI"
    score: dict[str, int] = defaultdict(int)
    for f in pr["files"]:
        if f["area"] in INFRA_AREAS:
            continue
        w = f["added"] + f["deleted"] + 1
        score[f["area"]] += w * 10 if f["kind"] in ("main", "resources") else w
    return max(score, key=score.get)


def area_kind(pr: dict, area: str) -> str:
    return next((a["kind"] for a in pr["areas"] if a["area"] == area), "infra")


def heuristic(pr: dict) -> dict:
    """Fallback judgement when no LLM/hand assessment exists for a PR."""
    sig, t = pr["signals"], pr["type"]
    api_change = bool(sig.get("deleted_classes") or sig.get("renamed_classes")
                      or sig.get("public_signatures_changed", 0) >= 3)
    breaking = "yes" if pr["breaking_marker"] else (
        "possible" if api_change or sig.get("config_params_changed") else "no")
    ca, cd = code_lines(pr)
    if pr["breaking_marker"]:
        impact = "high"
    elif t in ("test", "ci", "build", "chore", "docs", "style") or ca + cd < 40:
        impact = "low"
    elif sig.get("core_api") or sig.get("file_format") or ca + cd >= 400 or breaking != "no":
        impact = "medium"
    else:
        impact = "low"
    affects = []
    if api_change or sig.get("core_api"):
        affects.append("API")
    if sig.get("config_groups"):
        affects.append("Config")
    if sig.get("file_format") or sig.get("io"):
        affects.append("Input/Output")
    if sig.get("events"):
        affects.append("Events")
    if t == "build":
        affects.append("Build")
    return {"impact": impact, "breaking": breaking, "affects": affects, "heuristic": True}


def normalize(j: dict) -> dict:
    j = dict(j)
    j["impact"] = NORMALIZE.get(j["impact"], j["impact"])
    j["breaking"] = NORMALIZE.get(j["breaking"], j["breaking"])
    j["affects"] = [NORMALIZE.get(x, x) for x in j.get("affects", [])]
    return j


def enrich(data: dict, assessment: dict | None) -> list[dict]:
    judged = (assessment or {}).get("prs", {})
    out = []
    for pr in data["prs"]:
        j = normalize(judged.get(str(pr["number"])) or heuristic(pr))
        area = j.get("area") or primary_area(pr)  # the assessment may correct the area
        others = [] if area == "Build & CI" else [
            a["area"] for a in pr["areas"]
            if a["area"] not in (area, *INFRA_AREAS) and a["added"] + a["deleted"] > 0]
        out.append({**pr, "j": j, "area": area, "other_areas": others,
                    "area_kind": area_kind(pr, area) if area != "Build & CI" else "infra",
                    "type_label": j.get("type_label") or TYPE_LABELS.get(pr["type"] or "", "Other")})
    return out


def area_sort_key(area: str) -> tuple:
    return (0, area) if area == "core" else (2, area) if area == "Build & CI" else (1, area.lower())


def stats(prs: list[dict]) -> dict:
    s = {"n": len(prs), "added": sum(p["added"] for p in prs), "deleted": sum(p["deleted"] for p in prs)}
    test = sum(v["added"] + v["deleted"] for p in prs for k, v in p["by_kind"].items() if k in ("test", "testdata"))
    s["test_share"] = test / max(1, s["added"] + s["deleted"])
    s["authors"] = sorted({p["author"] for p in prs if not p["is_bot"]})
    s["breaking"] = [p for p in prs if p["j"]["breaking"] == "yes"]
    s["breaking_flagged"] = [p for p in s["breaking"] if p["breaking_marker"]]
    s["possible"] = [p for p in prs if p["j"]["breaking"] == "possible"]
    s["bots"] = [p for p in prs if p["is_bot"]]
    return s


# ---------------------------------------------------------------- fonts & styles
def register_fonts() -> None:
    files = {"Fira": "FiraSans-Regular.ttf", "Fira-It": "FiraSans-Italic.ttf", "Fira-Md": "FiraSans-Medium.ttf",
             "Fira-Sb": "FiraSans-SemiBold.ttf", "Fira-Bd": "FiraSans-Bold.ttf", "Fira-BdIt": "FiraSans-BoldItalic.ttf",
             "Fira-Lt": "FiraSans-Light.ttf", "Mono": "DejaVuSansMono.ttf", "Sym": "DejaVuSans.ttf"}
    for name, file in files.items():
        pdfmetrics.registerFont(TTFont(name, str(FONTS / file)))
    addMapping("Fira", 0, 0, "Fira")
    addMapping("Fira", 1, 0, "Fira-Sb")
    addMapping("Fira", 0, 1, "Fira-It")
    addMapping("Fira", 1, 1, "Fira-BdIt")
    for b in (0, 1):
        for i in (0, 1):
            addMapping("Mono", b, i, "Mono")
            addMapping("Sym", b, i, "Sym")


def style(name: str, parent: ParagraphStyle | None = None, **kw) -> ParagraphStyle:
    if parent is not None:  # derive: keep the parent's font, size and colour
        return ParagraphStyle(name, parent=parent, **kw)
    base = dict(fontName="Fira", fontSize=9.4, leading=13.4, textColor=TEXT)
    base.update(kw)
    return ParagraphStyle(name, **base)


ST = {
    "overline": style("overline", fontName="Fira-Md", fontSize=8.4, leading=11, textColor=colors.HexColor(LINK)),
    "title": style("title", fontName="Fira-Sb", fontSize=23, leading=27, spaceBefore=3, spaceAfter=3),
    "meta": style("meta", fontSize=8.6, leading=12, textColor=TEXT2),
    "h1": style("h1", fontName="Fira-Sb", fontSize=14, leading=18, spaceBefore=4, spaceAfter=6),
    "h2": style("h2", fontName="Fira-Sb", fontSize=11.6, leading=15, spaceBefore=12, spaceAfter=2),
    "h2s": style("h2s", fontName="Fira-Sb", fontSize=11.6, leading=15, spaceBefore=14, spaceAfter=4),
    "body": style("body"),
    "small": style("small", fontSize=8, leading=11, textColor=TEXT2),
    "bullet": style("bullet", leftIndent=11, bulletIndent=1, spaceAfter=3.2),
    "item": style("item", fontSize=9.1, leading=13, leftIndent=11, bulletIndent=1, spaceAfter=3.4),
    "kpi_num": style("kpi_num", fontName="Fira-Sb", fontSize=17, leading=20),
    "kpi_lbl": style("kpi_lbl", fontSize=7.8, leading=10, textColor=TEXT2),
    "th": style("th", fontName="Fira-Md", fontSize=7.3, leading=9, textColor=TEXT2),
    "td": style("td", fontSize=7.9, leading=10.1),
    "td_r": style("td_r", fontSize=7.9, leading=10.1, alignment=TA_RIGHT),
    "td_s": style("td_s", fontSize=7.3, leading=9.4, textColor=TEXT2),
    "group": style("group", fontName="Fira-Sb", fontSize=8.4, leading=10.5),
    "chips": style("chips", fontSize=8, leading=11, textColor=TEXT2, spaceAfter=3),
    "box": style("box", fontSize=8.8, leading=12.4),
    "banner": style("banner", fontSize=8.6, leading=12),
}
ST["th_r"] = style("th_r", parent=ST["th"], alignment=TA_RIGHT)
ST["method"] = style("method", parent=ST["small"], leftIndent=9, bulletIndent=0, spaceAfter=2.4)


# ---------------------------------------------------------------- flowables
class Badge(Flowable):
    def __init__(self, text: str, bg, fg, width: float = 13.5 * mm, height: float = 4.6 * mm, size: float = 7.1):
        super().__init__()
        self.text, self.bg, self.fg, self.width, self.height, self.size = text, bg, fg, width, height, size

    def wrap(self, aw, ah):
        return self.width, self.height

    def draw(self):
        c = self.canv
        c.setFillColor(self.bg)
        c.roundRect(0, 0, self.width, self.height, 1.6, stroke=0, fill=1)
        c.setFillColor(self.fg)
        c.setFont("Fira-Md", self.size)
        c.drawCentredString(self.width / 2, 1.45 * mm, self.text)


class Bar(Flowable):
    """Single-series horizontal bar with a rounded data end, anchored left."""

    def __init__(self, frac: float, width: float, height: float = 2.6 * mm):
        super().__init__()
        self.frac, self.width, self.height = max(0.0, min(1.0, frac)), width, height

    def wrap(self, aw, ah):
        return self.width, self.height

    def draw(self):
        w = max(1.2, self.frac * self.width)
        self.canv.setFillColor(SERIES)
        self.canv.roundRect(0, 0, w, self.height, min(1.3, w / 2), stroke=0, fill=1)


class DigestDoc(BaseDocTemplate):
    """Adds PDF bookmarks for section headings."""
    OUTLINE = {"h1": 0, "h2s": 0, "h2": 1}

    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph) and flowable.style.name in self.OUTLINE:
            key = f"sec{id(flowable)}"
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(flowable.getPlainText(), key, level=self.OUTLINE[flowable.style.name])


def footer_painter(left: str, total: int | None):
    """onPage callback; the total page count comes from a first layout pass."""
    def paint(canv: rl_canvas.Canvas, doc) -> None:
        canv.saveState()
        canv.setStrokeColor(RULE)
        canv.setLineWidth(0.5)
        canv.line(MARGIN_X, 11.5 * mm, PAGE_W - MARGIN_X, 11.5 * mm)
        canv.setFont("Fira", 7.4)
        canv.setFillColor(TEXT2)
        canv.drawString(MARGIN_X, 8 * mm, left)
        page = canv.getPageNumber()
        canv.drawRightString(PAGE_W - MARGIN_X, 8 * mm, f"Page {page} of {total}" if total else f"Page {page}")
        canv.restoreState()
    return paint


def dot(color: str, size: float = 6.5) -> str:
    return f'<font name="Sym" size="{size}" color="{color}">●</font>'


def breaking_markup(pr: dict) -> str:
    b = pr["j"]["breaking"]
    if b == "yes":
        sub = "flagged" if pr["breaking_marker"] else "not flagged"
        return f'{dot(CRITICAL)} <b>Yes</b><br/><font size="6.6" color="#5c5c5c">{sub}</font>'
    if b == "possible":
        return f"{dot(SERIOUS)} Possible"
    return '<font color="#5c5c5c">–</font>'


def delta_markup(a: int, d: int) -> str:
    return f'<font color="{PLUS}">+{num(a)}</font><br/><font color="{MINUS}">−{num(d)}</font>'


# ---------------------------------------------------------------- PDF sections
def kpi_tiles(s: dict) -> Table:
    nb, nf = len(s["breaking"]), len(s["breaking_flagged"])
    flag_text = ("none found" if nb == 0 else "all flagged" if nf == nb
                 else "none flagged" if nf == 0 else f"only {nf} flagged")
    tiles = [
        (num(s["n"]), "merged PRs<br/>" + (f"incl. {len(s['bots'])} by Dependabot" if s["bots"]
                                             else "none by Dependabot")),
        (num(len(s["authors"])), "contributors<br/>excluding bots"),
        (f'+{num(s["added"])}', f'lines added, <font color="{MINUS}">−{num(s["deleted"])}</font> removed<br/>'
                                f'tests: {round(s["test_share"] * 100)}%'),
        (num(nb), f"breaking changes<br/>{flag_text}"),
    ]
    cells: list = []
    for n_, lbl in tiles:
        cells += [[Paragraph(n_, ST["kpi_num"]), Paragraph(lbl, ST["kpi_lbl"])], ""]
    gap = 3 * mm
    w = (CONTENT_W - 3 * gap) / 4
    t = Table([cells[:-1]], colWidths=[w, gap, w, gap, w, gap, w])
    cmds = [("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 8),
            ("RIGHTPADDING", (0, 0), (-1, -1), 6), ("TOPPADDING", (0, 0), (-1, -1), 7),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 8)]
    cmds += [("BACKGROUND", (i, 0), (i, 0), SURFACE) for i in range(0, 7, 2)]
    cmds += [c for i in range(1, 7, 2) for c in (("LEFTPADDING", (i, 0), (i, 0), 0), ("RIGHTPADDING", (i, 0), (i, 0), 0))]
    t.setStyle(TableStyle(cmds))
    return t


def preliminary_banner(data: dict) -> Table:
    pill = Badge("PRELIMINARY", colors.HexColor(WARNING), TEXT, width=24 * mm, size=7.4)
    text = Paragraph(f"Month in progress: this report covers merges up to "
                     f"{long_date(data['generated_at'], with_time=True)}. "
                     "The final report follows after the end of the month.", ST["banner"])
    t = Table([[pill, text]], colWidths=[27 * mm, CONTENT_W - 27 * mm])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#fff7e3")),
                           ("LEFTPADDING", (0, 0), (-1, -1), 6), ("TOPPADDING", (0, 0), (-1, -1), 5),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
    return t


def area_overview(prs: list[dict]) -> Table:
    groups: dict[str, list[dict]] = defaultdict(list)
    for p in prs:
        groups[p["area"]].append(p)
    rows_data = sorted(groups.items(), key=lambda kv: (-len(kv[1]), area_sort_key(kv[0])))
    max_n = max(len(v) for v in groups.values())
    bar_w = 38 * mm
    rows = [[Paragraph("Area", ST["th"]), Paragraph("PRs", ST["th_r"]), "", Paragraph("Lines +/−", ST["th_r"]),
             Paragraph("Breaking", ST["th"]), Paragraph("Highest impact", ST["th"])]]
    for area, items in rows_data:
        kind = "contrib" if items[0]["area_kind"] == "contrib" else ""
        label = f"<b>{html.escape(area)}</b>" + (f' <font size="6.8" color="#5c5c5c">{kind}</font>' if kind else "")
        a, d = sum(p["added"] for p in items), sum(p["deleted"] for p in items)
        nb = sum(1 for p in items if p["j"]["breaking"] == "yes")
        npos = sum(1 for p in items if p["j"]["breaking"] == "possible")
        br = ([f"{dot(CRITICAL)} {nb}"] if nb else []) + ([f"{dot(SERIOUS)} {npos}"] if npos else [])
        top = min((p["j"]["impact"] for p in items), key=lambda x: IMPACT_ORDER[x])
        bg, fg = IMPACT_STYLE[top]
        rows.append([Paragraph(label, ST["td"]), Paragraph(str(len(items)), ST["td_r"]),
                     Bar(len(items) / max_n, bar_w),
                     Paragraph(f'<font color="{PLUS}">+{num(a)}</font>  <font color="{MINUS}">−{num(d)}</font>',
                               ST["td_r"]),
                     Paragraph("  ".join(br) if br else '<font color="#5c5c5c">–</font>', ST["td"]),
                     Badge(top.capitalize(), bg, fg)])
    widths = [48 * mm, 10 * mm, bar_w + 4 * mm, 32 * mm, 20 * mm, 0]
    widths[-1] = CONTENT_W - sum(widths[:-1])
    t = Table(rows, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LINEBELOW", (0, 0), (-1, 0), 0.6, TEXT2),
        ("LINEBELOW", (0, 1), (-1, -1), 0.35, RULE), ("TOPPADDING", (0, 0), (-1, -1), 3.2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.2), ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3), ("LEFTPADDING", (2, 1), (2, -1), 8)]))
    return t


def pr_table(prs: list[dict], repo: str) -> Table:
    heads = ["PR", "Title", "Type", "Impact", "Breaking", "Affects", "+/−", "Date"]
    rows = [[Paragraph(h, ST["th_r"] if h == "+/−" else ST["th"]) for h in heads]]
    cmds = [("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, 0), 0.6, TEXT2),
            ("TOPPADDING", (0, 0), (-1, -1), 3.4), ("BOTTOMPADDING", (0, 0), (-1, -1), 3.6),
            ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3)]
    groups: dict[str, list[dict]] = defaultdict(list)
    for p in prs:
        groups[p["area"]].append(p)
    for area in sorted(groups, key=area_sort_key):
        items = sorted(groups[area], key=lambda p: p["merged_at"])
        a, d = sum(p["added"] for p in items), sum(p["deleted"] for p in items)
        kind = " · contrib" if items[0]["area_kind"] == "contrib" else ""
        r = len(rows)
        rows.append([Paragraph(f'{html.escape(area)}<font name="Fira" size="7.4" color="#5c5c5c">{kind} · '
                               f'{len(items)} PR{"s" if len(items) != 1 else ""} · +{num(a)} / −{num(d)}</font>',
                               ST["group"])] + [""] * 7)
        cmds += [("SPAN", (0, r), (-1, r)), ("BACKGROUND", (0, r), (-1, r), SURFACE),
                 ("TOPPADDING", (0, r), (-1, r), 3), ("BOTTOMPADDING", (0, r), (-1, r), 3),
                 ("NOSPLIT", (0, r), (-1, r + 1))]  # keep the group header with its first row
        for p in items:
            j = p["j"]
            scope = "|".join(p["scopes"])
            prefix = ""
            if scope and scope.lower() not in (area.lower(), "deps") and p["conventional"]:
                prefix = f'<font color="#5c5c5c">{html.escape(scope)}:</font> '
            sub = [html.escape(p["author"].replace("[bot]", ""))]
            if p["other_areas"]:
                sub.append("also: " + ", ".join(html.escape(x) for x in p["other_areas"][:3]))
            title = (f'{prefix}{html.escape(p["description"])}<br/>'
                     f'<font size="6.8" color="#5c5c5c">{" · ".join(sub)}</font>')
            bg, fg = IMPACT_STYLE[j["impact"]]
            r = len(rows)
            rows.append([
                Paragraph(f'<a href="{p["url"]}" color="{LINK}">#{p["number"]}</a>', ST["td"]),
                Paragraph(title, ST["td"]),
                Paragraph(html.escape(p["type_label"]), ST["td"]),
                Badge(j["impact"].capitalize() + ("*" if j.get("heuristic") else ""), bg, fg),
                Paragraph(breaking_markup(p), ST["td"]),
                Paragraph(" · ".join(html.escape(x) for x in j.get("affects", [])) or
                          '<font color="#5c5c5c">–</font>', ST["td_s"]),
                Paragraph(delta_markup(p["added"], p["deleted"]), ST["td_r"]),
                Paragraph(short_date(p["merged_at"]), ST["td"]),
            ])
            cmds.append(("LINEBELOW", (0, r), (-1, r), 0.35, RULE))
            if j["breaking"] == "yes":
                cmds.append(("LINEBEFORE", (0, r), (0, r), 1.6, colors.HexColor(CRITICAL)))
    widths = [12.5 * mm, 60.5 * mm, 20 * mm, 15.5 * mm, 18 * mm, 21.5 * mm, 16 * mm, 0]
    widths[-1] = CONTENT_W - sum(widths[:-1])
    t = Table(rows, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle(cmds))
    return t


def topic_block(topic: dict, by_num: dict, repo: str) -> list:
    out = [CondPageBreak(45 * mm), Paragraph(html.escape(topic["title"]), ST["h2"])]
    chips = []
    for n in topic["prs"]:
        b = by_num.get(n, {}).get("j", {}).get("breaking")
        mark = f" {dot(CRITICAL, 6)}" if b == "yes" else f" {dot(SERIOUS, 6)}" if b == "possible" else ""
        chips.append(f'<a href="{repo}/pull/{n}" color="{LINK}">#{n}</a>{mark}')
    breaking_here = any(by_num.get(n, {}).get("j", {}).get("breaking") == "yes" for n in topic["prs"])
    out.append(Paragraph("  ·  ".join(chips), ST["chips"]))
    if topic.get("summary"):
        out += [Paragraph(rich(topic["summary"], repo, 8.4), ST["body"]), Spacer(1, 3)]
    for it in topic.get("items", []):
        lead = f'<b><a href="{repo}/pull/{it["pr"]}" color="{LINK}">#{it["pr"]}</a></b>  ' if it.get("pr") else ""
        out.append(Paragraph(lead + rich(it["text"], repo, 8.2), ST["item"], bulletText="•"))
    if topic.get("action") and len(out) > 2:
        # the "What to do" box stays on the page of the last item
        out[-1:] = [KeepTogether([out[-1], Spacer(1, 3), action_box(topic, breaking_here, repo)])]
        return out
    if topic.get("action"):
        box = Table([[Paragraph("<b>What to do:</b>  " + rich(topic["action"], repo, 7.9), ST["box"])]],
                    colWidths=[CONTENT_W])
        box.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#fdf1f0") if breaking_here else SURFACE),
            ("LINEBEFORE", (0, 0), (0, -1), 2, colors.HexColor(CRITICAL) if breaking_here else SERIES),
            ("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
            ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
        out += [Spacer(1, 3), box]
    return out


def action_box(topic: dict, breaking_here: bool, repo: str) -> Table:
    box = Table([[Paragraph("<b>What to do:</b>  " + rich(topic["action"], repo, 7.9), ST["box"])]],
                colWidths=[CONTENT_W])
    box.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#fdf1f0") if breaking_here else SURFACE),
        ("LINEBEFORE", (0, 0), (0, -1), 2, colors.HexColor(CRITICAL) if breaking_here else SERIES),
        ("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
    return box


def deps_section(prs: list[dict], note: str | None, repo: str) -> list:
    bots = [p for p in prs if p["dependencies"]]
    if not bots:
        return []
    total = sum(len(p["dependencies"]) for p in bots)
    per = ", ".join(f'<a href="{p["url"]}" color="{LINK}">#{p["number"]}</a>: {len(p["dependencies"])}' for p in bots)
    out = [CondPageBreak(40 * mm), Paragraph("Dependencies", ST["h2s"]),
           Paragraph(f"{num(total)} version updates in {len(bots)} Dependabot PRs ({per}).", ST["body"]), Spacer(1, 3)]
    majors = [(p, d) for p in bots for d in p["dependencies"] if d["major"]]
    notable, seen = [], set()
    for p in bots:
        for d in p["dependencies"]:
            grp = next((g for g in NOTABLE_GROUPS if d["name"].startswith(g)), None)
            if grp and not d["major"] and grp not in seen:
                seen.add(grp)
                notable.append((p, d))
    rows = [[Paragraph(h, ST["th"]) for h in ("", "Library", "From", "To", "PR")]]
    for label, lst in (("Major", majors), ("Selection", notable[:8])):
        for k, (p, d) in enumerate(lst):
            rows.append([Paragraph(f"<b>{label}</b>" if k == 0 else "", ST["td"]),
                         Paragraph(f'<font name="Mono" size="7.2">{html.escape(d["name"])}</font>', ST["td"]),
                         Paragraph(html.escape(d["from"]), ST["td"]), Paragraph(html.escape(d["to"]), ST["td"]),
                         Paragraph(f'<a href="{p["url"]}" color="{LINK}">#{p["number"]}</a>', ST["td"])])
    if len(rows) > 1:
        t = Table(rows, colWidths=[18 * mm, 92 * mm, 26 * mm, 26 * mm, CONTENT_W - 162 * mm], repeatRows=1)
        t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, 0), 0.6, TEXT2),
                               ("LINEBELOW", (0, 1), (-1, -1), 0.35, RULE), ("TOPPADDING", (0, 0), (-1, -1), 2.4),
                               ("BOTTOMPADDING", (0, 0), (-1, -1), 2.6), ("LEFTPADDING", (0, 0), (-1, -1), 3)]))
        out.append(t)
    if note:
        out += [Spacer(1, 4), Paragraph(rich(note, repo, 7.6), ST["small"])]
    return out


def open_prs(data: dict, a: dict) -> tuple[list[dict], list[str], str | None]:
    """Open PRs: from the assessment if it lists them, else from the API data of collect.py."""
    if a.get("open_prs"):
        return a["open_prs"], a.get("open_prs_columns") or ["Author", "Updated"], a.get("open_prs_note")
    items = [o for o in data.get("open_prs") or [] if not o.get("is_bot")]
    return items, ["Author", "Updated"], None


def open_prs_section(data: dict, a: dict, repo: str) -> list:
    items, cols, note = open_prs(data, a)
    if not items:
        return []
    rows = [[Paragraph(h, ST["th"]) for h in ("PR", "Title", *cols)]]
    for o in items:
        draft = ' <font size="6.8" color="#5c5c5c">(draft)</font>' if o.get("draft") else ""
        rows.append([Paragraph(f'<a href="{repo}/pull/{o["number"]}" color="{LINK}">#{o["number"]}</a>', ST["td"]),
                     Paragraph(html.escape(o["title"]) + draft, ST["td"]), Paragraph(html.escape(o["who"]), ST["td"]),
                     Paragraph(short_date(o["date"]), ST["td"])])
    t = Table(rows, colWidths=[13 * mm, 104 * mm, 36 * mm, CONTENT_W - 153 * mm], repeatRows=1)
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, 0), 0.6, TEXT2),
                           ("LINEBELOW", (0, 1), (-1, -1), 0.35, RULE), ("TOPPADDING", (0, 0), (-1, -1), 2.6),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 2.8), ("LEFTPADDING", (0, 0), (-1, -1), 3)]))
    block = [Paragraph("Open pull requests with activity", ST["h2s"]), t]
    if note:
        block += [Spacer(1, 4), Paragraph(rich(note, repo, 7.6), ST["small"])]
    return [KeepTogether(block)]


def method_section(data: dict, a: dict, prs: list[dict]) -> list:
    mono = '<font name="Mono" size="7.2">{}</font>'.format
    example = next((p for p in prs if p.get("maven_version")), None)
    pts = [
        f"<b>Data source:</b> first-parent history of {mono('main')}, last merge in this report "
        f"{mono((data.get('last_commit') or data['head'])[:7])}. matsim-libs merges pull requests as squash "
        "commits, so the PR title and description are in the commit message. Line and file counts come from "
        f"{mono('git diff')} and include tests and test data.",
        f"<b>Area:</b> derived from the paths ({mono('matsim/')} = core, {mono('contribs/&lt;name&gt;/')} = contrib). "
        "The area with the most changed production-code lines is used; other areas are listed under the title.",
        "<b>Type:</b> from the Conventional Commits prefix of the title, which the matsim-libs CI enforces.",
        f"<b>Breaking:</b> <i>Yes · flagged</i> = title with {mono('!')} or {mono('BREAKING CHANGE:')} in the "
        "description. <i>Yes · not flagged</i> = found in the review: public API, config parameters, command options "
        "or outputs that users rely on are removed, renamed or change meaning. <i>Possible</i> = only in special "
        "setups, or in new, internal, DSim or rarely used parts. Changed defaults are not breaking but raise the impact.",
        "<b>Impact:</b> <i>High</i> = most users or most runs: core defaults or behaviour change results of typical "
        "runs, runs abort, or widely used core API breaks. <i>Medium</i> = users of one feature or contrib have to act "
        "or get noticeably different results; substantial new features. <i>Low</i> = everything else: internal "
        "changes, edge-case fixes, small options, DSim internals, tests, docs, build.",
        "<b>Affects:</b> API (Java code), Config, Input (input files), Output (output files), Events, "
        "Results (simulation results change), Build.",
        "<b>People:</b> contributors appear with their GitHub handle only. Names and e-mail addresses from "
        "commit metadata are not used.",
    ]
    if example:
        pts.append(f"<b>Maven versions:</b> each merge is deployed to the MATSim Maven repository as "
                   f"{mono(example['maven_version'].replace(str(example['number']), '&lt;number&gt;'))} "
                   f"(workflow deploy-on-pr-merge), e.g. #{example['number']} as {mono(example['maven_version'])}.")
    if a.get("assessed_by"):
        pts.append(f"<b>Assessments and texts:</b> {html.escape(a['assessed_by'])}. Generated automatically; "
                   "check the linked PR before relying on a statement.")
    else:
        pts.append("<b>Assessments:</b> heuristic, from diff signals only (marked with *).")
    if data.get("preliminary"):
        pts.append("<b>Preliminary:</b> the month is not over yet. The final report replaces this one.")
    return [KeepTogether([Paragraph("Method and legend", ST["h2s"])]
                         + [Paragraph(p, ST["method"], bulletText="•") for p in pts])]


def make_story(data: dict, a: dict, prs: list[dict], period: str) -> list:
    repo, s = data["repo"], stats(prs)
    by_num = {p["number"]: p for p in prs}
    last = data.get("last_commit") or data["head"]
    meta = (f'<a href="{repo}" color="{LINK}">{repo.replace("https://", "")}</a> · '
            f'<font name="Mono" size="7.8">main</font> up to <font name="Mono" size="7.8">{last[:7]}</font>')
    meta += (f" · as of {long_date(data['generated_at'], with_time=True)}" if data.get("preliminary")
             else f" · generated {long_date(data['generated_at'])}")
    story: list = [Paragraph("MATSIM-LIBS · MONTHLY CHANGE DIGEST", ST["overline"]),
                   Paragraph(html.escape(period), ST["title"]), Paragraph(meta, ST["meta"]), Spacer(1, 8)]
    if data.get("preliminary"):
        story += [preliminary_banner(data), Spacer(1, 8)]
    story += [kpi_tiles(s), Spacer(1, 12)]
    if a.get("tldr"):
        story.append(Paragraph("Highlights", ST["h1"]))
        story += [Paragraph(rich(t, repo, 8.5), ST["bullet"], bulletText="•") for t in a["tldr"]]
        story.append(Spacer(1, 8))
    story += [KeepTogether([Paragraph("Activity by area", ST["h1"]), area_overview(prs)]), Spacer(1, 4),
              Paragraph("Area = module with the most changed production-code lines. Lines include tests. "
                        "Dots: breaking (red: yes, orange: possible).", ST["small"]),
              CondPageBreak(80 * mm), Paragraph("All merged pull requests", ST["h1"]),
              Paragraph("Grouped by area, ordered by merge date within each group. A red edge marks breaking "
                        "changes. Titles without the type prefix; the scope is shown when it differs from the area.",
                        ST["small"]),
              Spacer(1, 5), pr_table(prs, repo)]
    if a.get("topics"):
        story += [CondPageBreak(100 * mm), Paragraph("Notable changes", ST["h1"])]
        for t in a["topics"]:
            story += topic_block(t, by_num, repo)
    story += deps_section(prs, a.get("dependencies_note"), repo)
    story += open_prs_section(data, a, repo)
    story += method_section(data, a, prs)
    return story


def build_pdf(data: dict, a: dict, prs: list[dict], path: str) -> None:
    register_fonts()
    period = period_label(data, a)
    status = " (preliminary)" if data.get("preliminary") else ""
    footer = f"matsim-libs · monthly change digest · {period}{status}"
    total = None
    for target in (io.BytesIO(), path):  # pass 1 counts pages, pass 2 writes the file
        doc = DigestDoc(target, pagesize=A4, leftMargin=MARGIN_X, rightMargin=MARGIN_X, topMargin=MARGIN_TOP,
                        bottomMargin=MARGIN_BOTTOM, title=f"matsim-libs change digest – {period}{status}",
                        author="matsim-digest", subject=f"Merged pull requests in {data['repo']}",
                        creator="matsim-digest (ReportLab)")
        frame = Frame(MARGIN_X, MARGIN_BOTTOM, CONTENT_W, PAGE_H - MARGIN_TOP - MARGIN_BOTTOM, id="f",
                      leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        doc.addPageTemplates([PageTemplate(id="p", frames=[frame], onPage=footer_painter(footer, total))])
        doc.build(make_story(data, a, prs, period))
        total = doc.page


# ---------------------------------------------------------------- Markdown
def build_md(data: dict, a: dict, prs: list[dict]) -> str:
    repo, s = data["repo"], stats(prs)
    period = period_label(data, a)
    by_num = {p["number"]: p for p in prs}
    last = (data.get("last_commit") or data["head"])[:7]
    L = [f"# matsim-libs change digest: {period}" + (" (preliminary)" if data.get("preliminary") else ""), ""]
    if data.get("preliminary"):
        L += [f"> **Preliminary.** Month in progress: covers merges up to "
              f"{long_date(data['generated_at'], with_time=True)}. The final report follows after the month ends.", ""]
    L += [f"`main` up to `{last}` · generated {long_date(data['generated_at'])}", "",
          f"**{s['n']}** merged PRs · **{len(s['authors'])}** contributors · "
          f"**+{num(s['added'])} / −{num(s['deleted'])}** lines · "
          f"**{len(s['breaking'])}** breaking changes ({len(s['breaking_flagged'])} flagged)", ""]
    if a.get("tldr"):
        L += ["## Highlights", ""] + [f"- {md(t, repo)}" for t in a["tldr"]] + [""]
    L += ["## All merged pull requests", "",
          "| PR | Area | Title | Type | Impact | Breaking | Affects | +/− | Date |",
          "|---|---|---|---|---|---|---|---:|---|"]
    for p in sorted(prs, key=lambda p: (area_sort_key(p["area"]), p["merged_at"])):
        j = p["j"]
        br = {"yes": "**Yes**" + (" (flagged)" if p["breaking_marker"] else " (not flagged)"),
              "possible": "Possible", "no": "–"}[j["breaking"]]
        title = p["description"].replace("|", "\\|")
        L.append(f"| [#{p['number']}]({p['url']}) | {p['area']} | {title} | {p['type_label']} | "
                 f"{j['impact'].capitalize()}{'*' if j.get('heuristic') else ''} | {br} | "
                 f"{', '.join(j.get('affects', [])) or '–'} | +{num(p['added'])} / −{num(p['deleted'])} | "
                 f"{short_date(p['merged_at'])} |")
    L.append("")
    if a.get("topics"):
        L += ["## Notable changes", ""]
        for t in a["topics"]:
            marks = [f"[#{n}]({repo}/pull/{n})" + (" ⚠" if by_num.get(n, {}).get("j", {}).get("breaking") == "yes"
                                                   else "") for n in t["prs"]]
            L += [f"### {t['title']}", "", " · ".join(marks), ""]
            if t.get("summary"):
                L += [md(t["summary"], repo), ""]
            for it in t.get("items", []):
                lead = f"**[#{it['pr']}]({repo}/pull/{it['pr']})** " if it.get("pr") else ""
                L.append(f"- {lead}{md(it['text'], repo)}")
            if t.get("action"):
                L += ["", f"> **What to do:** {md(t['action'], repo)}"]
            L.append("")
    majors = [(p, d) for p in prs for d in p["dependencies"] if d["major"]]
    if majors:
        L += ["## Dependencies: major updates", ""]
        L += [f"- `{d['name']}` {d['from']} → {d['to']} ([#{p['number']}]({p['url']}))" for p, d in majors]
        if a.get("dependencies_note"):
            L += ["", md(a["dependencies_note"], repo)]
        L.append("")
    items, _cols, note = open_prs(data, a)
    if items:
        L += ["## Open pull requests with activity", ""]
        L += [f"- [#{o['number']}]({repo}/pull/{o['number']}) {o['title']} ({o['who']}, {short_date(o['date'])})"
              for o in items]
        if note:
            L += ["", md(note, repo)]
        L.append("")
    return "\n".join(L)


def build_meta(data: dict, a: dict, prs: list[dict]) -> dict:
    s = stats(prs)
    return {"period": period_label(data, a), "since": data["since"], "until": data["until"],
            "preliminary": bool(data.get("preliminary")), "generated_at": data["generated_at"],
            "prs": s["n"], "contributors": len(s["authors"]), "added": s["added"], "deleted": s["deleted"],
            "breaking": len(s["breaking"]), "breaking_flagged": len(s["breaking_flagged"]),
            "possible": len(s["possible"]), "assessed": bool(a.get("prs"))}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", required=True)
    ap.add_argument("--assessment")
    ap.add_argument("--pdf")
    ap.add_argument("--md")
    ap.add_argument("--meta")
    args = ap.parse_args(argv)
    data = json.loads(Path(args.data).read_text(encoding="utf-8"))
    a = json.loads(Path(args.assessment).read_text(encoding="utf-8")) if args.assessment else {}
    prs = enrich(data, a)
    if args.pdf:
        build_pdf(data, a, prs, args.pdf)
    if args.md:
        Path(args.md).write_text(build_md(data, a, prs), encoding="utf-8")
    if args.meta:
        Path(args.meta).write_text(json.dumps(build_meta(data, a, prs), indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
