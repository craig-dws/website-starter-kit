#!/usr/bin/env python3
"""
build-fix-tracker.py

Build a multi-tab .xlsx from a JSON findings file. Used by
prompts/triage-final-check.md twice:

1. The developer's HUMAN CHECKS spreadsheet (required): every check only a
   person can do, one row each, with Pass/Fail and Notes columns to fill in.
   This is what the developer works from in the final checks task.
2. The full fix tracker: tab-per-fix-type, AI and human rows together.

Launch, email delivery and search-visibility items never go in either file.
They go to build-log/LAUNCH-ITEMS.md for the separate launch task.

Drag an .xlsx into Google Drive to open it as a Google Sheet with tabs intact.
Why a file, not a direct Google Sheet: the Drive connector only takes inline
content, and a binary .xlsx cannot be pushed through it reliably.

Input JSON:
{
  "title": "Client - Human checks (from final-check YYYY-MM-DD)",
  "overview": ["line one of context", "line two", ...],   // optional
  "columns": {"Human checks": [...]},                     // optional, per tab
  "tabs": {
    "Human checks": [[page, url, check, how, "", "", "", ""], ...rows],
    "Content":      [[page, url, section, issue, fix, owner, severity], ...],
    ...
  }
}
Columns: a tab named "Human checks" or "Waiting on client" uses the human
checks columns (Page, URL, Check, How to check, Pass/Fail, Notes, Done by,
Date) unless "columns" overrides it; every other tab uses the fix columns
(Page, URL, Section, Issue, Fix, Owner, Severity). Row 1 may be the header,
or omit it and the header is added. Pass/Fail gets a Pass / Fail / N/A
dropdown.

Usage:
  python .claude/tools/build-fix-tracker.py human.json build-log/<client>-human-checks.xlsx
  python .claude/tools/build-fix-tracker.py fixes.json build-log/<client>-prelaunch-fixes.xlsx
"""
import json, sys
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

COLS = ["Page", "URL", "Section", "Issue", "Fix", "Owner", "Severity"]
WIDTHS = [16, 34, 20, 46, 54, 16, 12]
HUMAN_COLS = ["Page", "URL", "Check", "How to check", "Pass/Fail", "Notes", "Done by", "Date"]
HUMAN_WIDTHS = [16, 34, 40, 54, 11, 40, 14, 12]
HUMAN_TABS = {"human checks", "waiting on client"}


def columns_for(name, spec):
    custom = spec.get("columns", {}).get(name)
    if custom:
        return custom, [max(12, min(54, len(c) * 3)) for c in custom]
    if name.strip().lower() in HUMAN_TABS:
        return HUMAN_COLS, HUMAN_WIDTHS
    return COLS, WIDTHS


def main():
    if len(sys.argv) < 3:
        sys.exit("usage: build-fix-tracker.py findings.json output.xlsx")
    spec = json.load(open(sys.argv[1], encoding="utf-8"))
    out = sys.argv[2]

    wb = openpyxl.Workbook()
    head = Font(bold=True, color="FFFFFF")
    fill = PatternFill("solid", fgColor="262B44")
    wrap = Alignment(wrap_text=True, vertical="top")

    ov = wb.active
    ov.title = "Overview"
    ov.column_dimensions["A"].width = 115
    ov.append([spec.get("title", "Pre-launch fix tracker")])
    ov["A1"].font = Font(bold=True, size=14)
    for line in spec.get("overview", []):
        ov.append([line])

    for name, rows in spec.get("tabs", {}).items():
        cols, widths = columns_for(name, spec)
        ws = wb.create_sheet(name[:31])
        # add the header unless the first row already looks like one
        if not rows or [str(c).strip() for c in rows[0][:2]] != cols[:2]:
            ws.append(cols)
        for r in rows:
            ws.append(r)
        for c in range(1, len(cols) + 1):
            ws.cell(1, c).font = head
            ws.cell(1, c).fill = fill
        for i, w in enumerate(widths, 1):
            ws.column_dimensions[get_column_letter(i)].width = w
        for row in ws.iter_rows(min_row=2):
            for cell in row:
                cell.alignment = wrap
        if "Pass/Fail" in cols and ws.max_row > 1:
            col = get_column_letter(cols.index("Pass/Fail") + 1)
            dv = DataValidation(type="list", formula1='"Pass,Fail,N/A"', allow_blank=True)
            ws.add_data_validation(dv)
            dv.add(f"{col}2:{col}{ws.max_row}")
        ws.freeze_panes = "A2"

    wb.save(out)
    n = sum(ws.max_row - 1 for ws in wb.worksheets if ws.title != "Overview")
    print(f"wrote {out}: {len(wb.worksheets)} tabs, {n} rows")
    print("tabs:", [ws.title for ws in wb.worksheets])
    print("To share as a Google Sheet: drag this .xlsx into Google Drive.")


if __name__ == "__main__":
    main()
