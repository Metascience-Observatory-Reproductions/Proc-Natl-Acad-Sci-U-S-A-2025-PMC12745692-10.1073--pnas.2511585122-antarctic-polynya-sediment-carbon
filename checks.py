"""Consistency checks on Supplementary Data 3 (sd03.csv) that need no random-number generator.

1. What the sheet holds: rows, cores, rows with an end-member fraction and standard deviations.
2. Fmar and Fterr are a deterministic function of Corg/Ntot (a two-end-member line), not of MixSIAR.
3. Fmar_sd and Fterr_sd differ in every row although Fmar + Fterr = 1.
4. Fmar_sd and Fterr_sd are unrelated to anything else in the sheet and are flat on 0.08-0.18.
5. Fractions held at 0 or 1 still carry a standard deviation of 0.08-0.18.
6. Stream positions: which rows share a draw, which draws no row uses (uses RUNS from replay.py).
7. The paper's sample counts versus the sheet's.

Run:  python checks.py      (numpy only)
"""

import csv
import math
from pathlib import Path

import numpy as np

from replay import RUNS

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "sd03.csv", encoding="utf-8")))


def col(name, only=None):
    idx = [r for r in rows if r[name] != "" and (only is None or only(r))]
    return np.array([float(r[name]) for r in idx])


def both(a, b):
    sel = [r for r in rows if r[a] != "" and r[b] != ""]
    return np.array([float(r[a]) for r in sel]), np.array([float(r[b]) for r in sel])


has = [r for r in rows if r["Fmar_sd"] != ""]

print("1. The sheet")
print(f"   {len(rows)} data rows, {len({r['Core ID'] for r in rows})} core IDs; "
      f"{len(has)} rows have Fmar, Fterr, Fmar_sd and Fterr_sd "
      f"({len({r['Core ID'] for r in has})} core IDs); {len(rows) - len(has)} rows have none of them")
print(f"   rows with Corg/Ntot: {sum(r['Corg/Ntot ratio'] != '' for r in rows)}; "
      f"rows with both Corg/Ntot and Fmar: {sum(r['Corg/Ntot ratio'] != '' and r['Fmar'] != '' for r in rows)}")

print("\n2. Fmar versus Corg/Ntot")
cn, fm = both("Corg/Ntot ratio", "Fmar")
_, ft = both("Corg/Ntot ratio", "Fterr")
line = np.clip((15.0 - cn) / 11.0, 0.0, 1.0)
print(f"   max |Fmar - clip((15 - Corg/Ntot)/11, 0, 1)| = {np.abs(fm - line).max():.1e} over {len(cn)} rows")
print(f"   max |Fmar + Fterr - 1| = {np.abs(fm + ft - 1).max():.1e}")
print(f"   i.e. a straight line between Corg/Ntot = 4 (marine, Fmar = 1) and 15 (terrestrial, Fmar = 0); "
      f"the Methods give end-members 5.6 +- 2.0 (marine) and 12.8 +- 2.0 (terrestrial)")
alt = np.clip((12.8 - cn) / (12.8 - 5.6), 0.0, 1.0)
print(f"   with the Methods' end-members instead, max |Fmar - fraction| = {np.abs(fm - alt).max():.2f}, "
      f"{int((np.abs(fm - alt) > 1e-6).sum())} of {len(cn)} rows differ")
print(f"   Fmar = 0 in {int((fm == 0).sum())} rows, Fmar = 1 in {int((fm == 1).sum())} rows")

print("\n3. Fmar_sd versus Fterr_sd")
a, b = both("Fmar_sd", "Fterr_sd")
print(f"   rows where the two standard deviations are equal: {int((a == b).sum())} of {len(a)}")
print(f"   median |Fmar_sd - Fterr_sd| = {np.median(np.abs(a - b)):.3f}; "
      f"for two fractions that sum to 1 the two standard deviations are identical")

print("\n4. Relation to the other columns")
fsd = {"Fmar_sd": a, "Fterr_sd": b}
_, fm2 = both("Fmar_sd", "Fmar")
_, cn2 = both("Fmar_sd", "Corg/Ntot ratio")
_, age = both("Fmar_sd", "Age kyr BP")
for name, v in fsd.items():
    d = np.sort(v)
    n = len(d)
    ks = max(np.max(np.arange(1, n + 1) / n - (d - 0.08) / 0.10), np.max((d - 0.08) / 0.10 - np.arange(0, n) / n))
    lam = (math.sqrt(n) + 0.12 + 0.11 / math.sqrt(n)) * ks
    p = 2 * sum((-1) ** (k - 1) * math.exp(-2 * k * k * lam * lam) for k in range(1, 101))
    print(f"   {name}: min {d[0]:.6f}, max {d[-1]:.6f}, mean {v.mean():.4f}, sd {v.std(ddof=1):.4f} "
          f"(uniform on 0.08-0.18: 0.1300, 0.0289); Kolmogorov-Smirnov D = {ks:.3f}, p = {p:.2f}")
    print(f"      correlation with Fmar {np.corrcoef(v, fm2)[0, 1]:+.3f}, Corg/Ntot {np.corrcoef(v, cn2)[0, 1]:+.3f}, "
          f"age {np.corrcoef(v, age)[0, 1]:+.3f}")
print(f"   correlation Fmar_sd vs Fterr_sd {np.corrcoef(a, b)[0, 1]:+.3f}")

print("\n5. Fractions held at 0 or 1")
edge = [r for r in has if float(r["Fmar"]) in (0.0, 1.0)]
e1 = [float(r["Fmar_sd"]) for r in edge]
e2 = [float(r["Fterr_sd"]) for r in edge]
print(f"   {len(edge)} rows have Fmar equal to 0 or 1; their Fmar_sd runs {min(e1):.3f}-{max(e1):.3f}, "
      f"Fterr_sd {min(e2):.3f}-{max(e2):.3f}")

print("\n6. Stream positions (Fmar_sd at position p, Fterr_sd at p + 1500)")
by_row = {int(r["sheet_row"]): r for r in rows}
pos_rows = {}
for first, last, pos in RUNS:
    for sr in range(first, last + 1):
        if by_row[sr]["Fmar_sd"] != "":
            pos_rows.setdefault(pos, []).append(sr)
            pos += 1
used = sorted(pos_rows)
print(f"   {sum(len(v) for v in pos_rows.values())} rows use {len(used)} distinct positions of the first 1500 "
      f"(positions {used[0]}-{used[-1]}); {1500 - len(used)} positions are used by no row")
dup = {p: v for p, v in pos_rows.items() if len(v) > 1}
print(f"   {len(dup)} positions are used by two rows, which then hold the same two values:")
groups = {}
for p, v in sorted(dup.items()):
    key = (by_row[v[0]]["Core ID"], by_row[v[1]]["Core ID"])
    groups.setdefault(key, []).append((p, v))
for (c1, c2), items in groups.items():
    print(f"      {c1} (sheet rows {min(v[0] for _, v in items)}-{max(v[0] for _, v in items)}) and "
          f"{c2} (rows {min(v[1] for _, v in items)}-{max(v[1] for _, v in items)}): {len(items)} positions")
first_unused = [p for p in range(1500) if p not in pos_rows]
spans, s = [], None
for p in first_unused:
    if s is None or p != s[1] + 1:
        s = [p, p]
        spans.append(s)
    else:
        s[1] = p
print(f"   unused positions form {len(spans)} stretches; the longest is "
      f"{max(spans, key=lambda x: x[1] - x[0])[0]}-{max(spans, key=lambda x: x[1] - x[0])[1]} "
      f"({max(x[1] - x[0] + 1 for x in spans)} positions)")
n_first = sum(1 for r in range(RUNS[0][0], RUNS[0][1] + 1) if by_row[r]["Fmar_sd"] != "")
print(f"   {len(RUNS)} stretches of consecutive positions in sheet order; the first covers sheet rows "
      f"{RUNS[0][0]}-{RUNS[0][1]} ({n_first} rows with values, positions 0-{n_first - 1})")
print(f"   the last 3 stretches (sheet rows {RUNS[-3][0]}-{RUNS[-1][1]}) restart at earlier positions "
      f"({RUNS[-3][2]}, {RUNS[-2][2]}, {RUNS[-1][2]}), all in core {by_row[RUNS[-1][0]]['Core ID']}")

print("\n7. The paper's counts versus the sheet")
print("   paper: 'We collected 86 sediment cores and 271 surface sediment samples ... encompassing "
      "biogeochemical data from 3,050 subsamples (Dataset S3)'")
print(f"   sheet: {len(rows)} rows, {len({r['Core ID'] for r in rows})} distinct Core ID values")

print("\n8. How likely is a chance match?")
per = 1500 * 1e-8 / 0.10
print(f"   a value printed to 8 decimals within 0.08-0.18 equals one of 1500 given draws with probability about "
      f"{per:.1e} (1500 x 1e-8 / 0.10); replay.py finds a position for each of the {len(has)} Fmar_sd values")
print("   and takes Fterr_sd at that position + 1500 with no further freedom; all of them equal the published value")
print("\n9. Fmar by age (the Results say the marine fraction rose 'from 32 to 69% over the Holocene')")
ages, fm_a = both("Age kyr BP", "Fmar")
for lo, hi in ((0, 1), (1, 2), (2, 4), (4, 6), (6, 8), (8, 10), (10, 12), (12, 1e9)):
    s = (ages > lo) & (ages <= hi)
    print(f"   age {lo}-{'' if hi > 1e8 else hi} kyr BP: {int(s.sum()):4d} rows, mean Fmar {fm_a[s].mean():.3f}")
print("   (the sheet's Fmar is per sample, not the figure's binned series; compare with SI Appendix Fig. S4)")
