"""Transcribe Supplementary Data 3 (pnas.2511585122.sd03-original-v1.xlsx) to sd03.csv.

Not needed to run the replay (sd03.csv is committed). Needs openpyxl and the workbook in
sources/ (the PMC Open Access supplementary file of PMC12745692, kept out of the repository).
Every column of the one sheet is kept under the paper's own column name; empty cells stay empty.
"""
import csv
from pathlib import Path

import openpyxl

HERE = Path(__file__).resolve().parent
ws = openpyxl.load_workbook(HERE / "sources" / "pnas.2511585122.sd03-original-v1.xlsx", data_only=True).active
rows = list(ws.iter_rows(values_only=True))
with open(HERE / "sd03.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["sheet_row"] + [str(h) for h in rows[0]])
    for i, r in enumerate(rows[1:], start=2):          # sheet_row = the row number in Excel
        w.writerow([i] + ["" if v is None else repr(v) if isinstance(v, float) else v for v in r])
print(f"{len(rows) - 1} data rows, {len(rows[0])} columns")
