#!/usr/bin/env python3
# Builds the Excel copy of the store. Values are kept as text so nothing is rounded.
import json, os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

HERE = os.path.dirname(os.path.abspath(__file__))
J = lambda n: json.load(open(os.path.join(HERE, n), encoding="utf-8"))

facts, news = J("facts.json"), J("news.json")
routes, tests, breakers = J("routes.json"), J("tests.json"), J("breakers.json")

INK = "1B2430"; MUTED = "6B7785"; PL = "B23A48"; RO = "2B6CB0"; HEAD = "EEF1F4"
thin = Side(style="thin", color="E2E7EC")
BOX = Border(bottom=thin)

wb = Workbook()

def sheet(title):
    ws = wb.create_sheet(title)
    ws.sheet_view.showGridLines = False
    return ws

def header(ws, row, cols, widths):
    for i, (c, w) in enumerate(zip(cols, widths), start=1):
        cell = ws.cell(row=row, column=i, value=c)
        cell.font = Font(bold=True, color=MUTED, size=9)
        cell.fill = PatternFill("solid", fgColor=HEAD)
        cell.alignment = Alignment(vertical="center")
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.row_dimensions[row].height = 20

def title(ws, text, sub=""):
    ws["A1"] = text; ws["A1"].font = Font(bold=True, size=14, color=INK)
    if sub:
        ws["A2"] = sub; ws["A2"].font = Font(size=9, color=MUTED)

# ---------------- cover ----------------
ws = wb.active; ws.title = "Cover"; ws.sheet_view.showGridLines = False
ws.column_dimensions["A"].width = 34
for col in "BCDEF": ws.column_dimensions[col].width = 15
ws["A1"] = "Poland and Romania: entry read for an early-to-mid development renewables IPP"
ws["A1"].font = Font(bold=True, size=15, color=INK)
ws["A2"] = "Store checked " + facts["meta"]["checked"] + " · " + str(len(facts["facts"])) + " figures · " + str(len(news["news"])) + " news items · every row carries its publisher and URL"
ws["A2"].font = Font(size=9, color=MUTED)

kpis = [
    ("Poland, 10-year baseload", "EUR 92.7/MWh", "solar capture EUR 63.5, wind EUR 80.4 (KYOS, Jun 2026)"),
    ("Poland, connection freed", "80+ GW", "in six months under the grid act; deposit PLN 30/kW"),
    ("Poland, 2026 solar auction", "PLN 180-327.77/MWh", "against a PLN 389/MWh reference"),
    ("Romania, grid before 2032", "0 MW", "offered for 2028-2031 in all ten zones"),
    ("Romania, connection right", "EUR 136,000-719,000/MW", "starting price, capacity 2032-2037"),
    ("Romania, CfD quota left", "about 740 MW", "after three rounds; no fourth round in the register"),
]
r = 4
for lab, val, sub in kpis:
    ws.cell(row=r, column=1, value=lab).font = Font(size=9, color=MUTED)
    c = ws.cell(row=r, column=2, value=val); c.font = Font(bold=True, size=12, color=INK)
    ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=3)
    ws.cell(row=r, column=4, value=sub).font = Font(size=9, color=MUTED)
    ws.merge_cells(start_row=r, start_column=4, end_row=r, end_column=7)
    r += 1

r += 1
ws.cell(row=r, column=1, value="The read").font = Font(bold=True, size=11)
r += 1
read = [
 ("Poland", "Enter now, but not as a solar merchant. The connection is cheap and being reallocated; wind earns 0.94 of baseload against solar's 0.60, and the PPA market is deep. Develop wind-led, with solar plus storage as the second string."),
 ("Romania", "Not greenfield. The connection right is the scarce asset and it is priced at EUR 136,000-719,000/MW for capacity from 2032; the CfD is nearly exhausted and prices at forward capture. Enter only by buying a live connection position."),
 ("When", "Poland through 2027. Romania is a 2027 decision, after the first grid auction clearing prices and the February 2027 application window."),
]
for lab, txt in read:
    ws.cell(row=r, column=1, value=lab).font = Font(bold=True, size=10, color=PL if lab == "Poland" else RO if lab == "Romania" else INK)
    c = ws.cell(row=r, column=2, value=txt); c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=7)
    ws.row_dimensions[r].height = 46
    r += 1
r += 1
ws.cell(row=r, column=1, value="How to read this").font = Font(bold=True, size=11)
r += 1
for line in [
 "One row per published figure, with publisher, URL and the date checked. No row is our own sum, estimate or projection.",
 "Where a publisher states a range or a phrase, the phrase is kept in the Value column and Unit is left blank.",
 "Sheets: Poland, Romania, Compare, Routes, News, Cautions, Sources. The web dashboard reads the same JSON files.",
]:
    ws.cell(row=r, column=1, value=line).font = Font(size=9, color=MUTED)
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=7)
    r += 1

# ---------------- country sheets ----------------
def country_sheet(name, code, colour):
    ws = sheet(name)
    title(ws, name + ": figures, with sources", "Every row is a published figure. Blank unit means the publisher gave a phrase, not a number.")
    header(ws, 4, ["Section", "Metric", "Value", "Unit", "Period", "Publisher", "URL", "Checked", "Note"],
           [11, 46, 26, 10, 16, 26, 52, 11, 52])
    r = 5
    for f in [x for x in facts["facts"] if x["country"] == code]:
        vals = [f["section"], f["metric"], f["value"], f["unit"], f["period"], f["source_name"], f["source_url"], f["checked"], f["note"]]
        for i, v in enumerate(vals, start=1):
            c = ws.cell(row=r, column=i, value=v)
            c.alignment = Alignment(wrap_text=True, vertical="top")
            c.font = Font(size=9, color=INK if i != 1 else colour, bold=(i == 1))
            c.border = BOX
        if isinstance(f["value"], str) and f["source_url"].startswith("http"):
            ws.cell(row=r, column=7).hyperlink = f["source_url"]
            ws.cell(row=r, column=7).font = Font(size=9, color="3B5A7A", underline="single")
        ws.row_dimensions[r].height = 30 if len(str(f["metric"])) < 70 else 42
        r += 1
    ws.freeze_panes = "C5"
    return ws

country_sheet("Poland", "PL", PL)
country_sheet("Romania", "RO", RO)

# ---------------- compare ----------------
ws = sheet("Compare")
title(ws, "Four tests, both countries", "The entry question is answered by these, not by a market description.")
header(ws, 4, ["Test", "Poland", "Romania", "Verdict"], [22, 62, 62, 40])
r = 5
for t in tests["tests"]:
    for i, v in enumerate([t["test"], t["pl"], t["ro"], t["verdict"]], start=1):
        c = ws.cell(row=r, column=i, value=v)
        c.alignment = Alignment(wrap_text=True, vertical="top")
        c.font = Font(size=9, bold=(i == 1)); c.border = BOX
    ws.row_dimensions[r].height = 58
    r += 1
r += 1
ws.cell(row=r, column=1, value="Key numbers").font = Font(bold=True, size=11)
r += 1
header(ws, r, ["Metric", "Poland", "Romania", "Source"], [34, 26, 26, 34])
r += 1
rows = [
 ("10-year baseload (2027-2036)", "EUR 92.7/MWh", "EUR 76.0/MWh", "KYOS, June 2026"),
 ("10-year solar capture", "EUR 63.5/MWh", "EUR 40.4/MWh", "KYOS, June 2026"),
 ("10-year wind capture", "EUR 80.4/MWh", "EUR 75.7/MWh", "KYOS, June 2026"),
 ("Connection conditions validity", "1 year", "12 months to authorise, or void", "Deloitte; STG Nations"),
 ("Capacity offered before 2028", "80+ GW released", "0 MW", "PSE; Momentum Energy"),
 ("Firm capacity payment", "PLN 465.02/kW-yr (2030)", "none operating", "URE; enspired"),
 ("Last auction price, solar", "PLN 180-327.77/MWh", "EUR 35.50-45.20/MWh", "pv magazine"),
]
for row in rows:
    for i, v in enumerate(row, start=1):
        c = ws.cell(row=r, column=i, value=v); c.font = Font(size=9); c.border = BOX
        c.alignment = Alignment(wrap_text=True, vertical="top")
    r += 1

# ---------------- routes ----------------
ws = sheet("Routes")
title(ws, "Revenue routes open to a new project", "What each route pays, who can use it, and where it stands today.")
header(ws, 4, ["Country", "Route", "What it pays", "Who can access", "Status", "Read"], [10, 30, 52, 34, 42, 46])
r = 5
for x in routes["routes"]:
    for i, v in enumerate([x["country"], x["route"], x["pays"], x["who"], x["status"], x["read"]], start=1):
        c = ws.cell(row=r, column=i, value=v); c.font = Font(size=9, bold=(i == 2)); c.border = BOX
        c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.row_dimensions[r].height = 44
    r += 1

# ---------------- news ----------------
ws = sheet("News")
title(ws, "News log", "What happened, why it changes the entry read, and where it was published.")
header(ws, 4, ["Date", "Country", "Headline", "What happened", "Why it matters", "Publisher", "URL"], [12, 9, 46, 62, 52, 26, 48])
r = 5
for x in sorted(news["news"], key=lambda k: k["date"], reverse=True):
    for i, v in enumerate([x["date"], x["country"], x["headline"], x["what"], x["why"], x["source_name"], x["source_url"]], start=1):
        c = ws.cell(row=r, column=i, value=v); c.font = Font(size=9, bold=(i == 3)); c.border = BOX
        c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.row_dimensions[r].height = 52
    r += 1

# ---------------- cautions ----------------
ws = sheet("Cautions")
title(ws, "What would break the read", "Risks are named, not buried. Each has the evidence behind it.")
header(ws, 4, ["Country", "Risk", "What it would do", "Evidence"], [9, 42, 70, 46])
r = 5
for b in breakers["breakers"]:
    ev = next((f for f in facts["facts"] if f["id"] == b["fact"]), {})
    for i, v in enumerate([b["country"], b["risk"], b["effect"], ev.get("source_name", "") + " — " + ev.get("source_url", "")], start=1):
        c = ws.cell(row=r, column=i, value=v); c.font = Font(size=9, bold=(i == 2)); c.border = BOX
        c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.row_dimensions[r].height = 52
    r += 1

# ---------------- sources ----------------
ws = sheet("Sources")
title(ws, "Sources", "Every publisher used, with the URL and how many figures it carries.")
header(ws, 4, ["Publisher", "URL", "Figures"], [40, 84, 9])
seen = {}
for f in facts["facts"]:
    seen.setdefault(f["source_name"], {"url": f["source_url"], "n": 0})["n"] += 1
r = 5
for k, v in sorted(seen.items(), key=lambda kv: -kv[1]["n"]):
    for i, val in enumerate([k, v["url"], v["n"]], start=1):
        c = ws.cell(row=r, column=i, value=val); c.font = Font(size=9); c.border = BOX
    ws.cell(row=r, column=2).hyperlink = v["url"]
    ws.cell(row=r, column=2).font = Font(size=9, color="3B5A7A", underline="single")
    r += 1

for s in wb.worksheets:
    s.sheet_properties.tabColor = {"Poland": PL, "Romania": RO}.get(s.title, "C9D2DB")

out = os.path.join(HERE, "poland-romania-energy.xlsx")
wb.save(out)
print("saved", out, os.path.getsize(out), "bytes")
