"""Regenerate the Fmar_sd and Fterr_sd columns of Supplementary Data 3 of PMC12745692.

Paper: "Warming substantially amplifies Antarctic coastal polynyas as key carbon sinks", PNAS 2025,
122(51): e2511585122. https://doi.org/10.1073/pnas.2511585122

The recipe (R, as the authors would probably have written it):

    set.seed(123)
    Fmar_sd  <- runif(1500, 0.08, 0.18)      # stream positions    0-1499
    Fterr_sd <- runif(1500, 0.08, 0.18)      # stream positions 1500-2999, the next 1500 draws

and each row of the sheet that has an Fmar_sd value holds the value at one position of the first
vector, and the value 1500 positions later in the second. The sheet rows are not in stream order:
RUNS lists, for each stretch of consecutive stream positions, the sheet rows that hold it.
Rows with an empty Fmar_sd take no value. The printed values are the draws rounded to 8 decimals.

This script needs only NumPy. It reimplements R's set.seed(123) + runif() (R's seed scrambling
LCG, then the Mersenne Twister, scaled by 2^-32) so that R itself is not required; replay.R does
the same in base R. It writes compare.csv and exits non-zero unless every cell is reproduced.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SEED, N_DRAWS, LO, HI, SECOND_OFFSET = 123, 3000, 0.08, 0.18, 1500

# (first sheet row, last sheet row, stream position of the first non-empty Fmar_sd in that stretch).
# Within a stretch the position goes up by one for every row that has an Fmar_sd value.
RUNS = [(2, 922, 0), (925, 927, 659), (930, 935, 664), (937, 937, 671), (940, 1016, 674),
        (1018, 1019, 752), (1021, 1026, 755), (1029, 1029, 763), (1031, 1189, 765),
        (1203, 1213, 937), (1215, 1215, 949), (1217, 1220, 951), (1222, 1241, 956),
        (1243, 1284, 977), (1286, 1316, 1020), (1321, 1337, 1055), (1351, 1390, 1088),
        (1400, 1412, 1137), (1538, 1539, 1275), (1541, 1541, 1278), (1543, 1543, 1280),
        (1545, 1914, 1282), (1916, 1971, 1444), (1972, 1990, 1435), (1991, 2010, 646),
        (2011, 2013, 586)]


def r_runif(seed, n, lo, hi):
    """R's set.seed(seed); runif(n, lo, hi) with the default Mersenne-Twister generator."""
    m = 0xFFFFFFFF
    s = seed & m
    for _ in range(50):                      # R's initial scrambling of the seed
        s = (69069 * s + 1) & m
    words = []
    for _ in range(625):                     # word 0 is the position counter, 1..624 the state
        s = (69069 * s + 1) & m
        words.append(s)
    bg = np.random.MT19937()
    bg.state = {"bit_generator": "MT19937",
                "state": {"key": np.array(words[1:], dtype=np.uint32), "pos": 624}}
    u = bg.random_raw(n).astype(np.float64) * 2.3283064365386963e-10
    u = np.where(u <= 0.0, 0.5 * 2.328306437080797e-10, u)
    u = np.where(1.0 - u <= 0.0, 1.0 - 0.5 * 2.328306437080797e-10, u)
    return lo + (hi - lo) * u


def main():
    stream = r_runif(SEED, N_DRAWS, LO, HI)
    rows = list(csv.DictReader(open(HERE / "sd03.csv", encoding="utf-8")))
    by_row = {int(r["sheet_row"]): r for r in rows}

    out, ok, n = [], 0, 0
    for first, last, pos in RUNS:
        for sheet_row in range(first, last + 1):
            r = by_row[sheet_row]
            if r["Fmar_sd"] == "" and r["Fterr_sd"] == "":
                continue
            rec = {"sheet_row": sheet_row, "Core ID": r["Core ID"],
                   "Sediment depth  (cm)": r["Sediment depth  (cm)"], "stream_position": pos}
            for col, off in (("Fmar_sd", 0), ("Fterr_sd", SECOND_OFFSET)):
                g = float(stream[pos + off])
                p = float(r[col])
                hit = abs(p - round(g, 8)) < 1e-12        # printed = draw rounded to 8 decimals
                d = p - g
                rec[col + "_published"] = r[col]
                rec[col + "_generated"] = repr(g)
                rec[col + "_diff"] = "0" if d == 0 else f"{d:.2e}"
                ok += hit
                n += 1
            out.append(rec)
            pos += 1

    covered = {int(x["sheet_row"]) for x in out}
    missing = [i for i, r in by_row.items() if (r["Fmar_sd"] or r["Fterr_sd"]) and i not in covered]
    n += 2 * len(missing)                                  # published values no run accounts for

    with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, list(out[0]))
        w.writeheader()
        w.writerows(out)

    print(f"stream: set.seed({SEED}); runif({N_DRAWS}, {LO}, {HI}); first draw {stream[0]!r}")
    print(f"{len(out)} sheet rows with Fmar_sd and Fterr_sd, {len(RUNS)} stretches of the stream")
    print(f"{ok} of {n} published cells reproduced exactly (Fmar_sd and Fterr_sd, 8 decimals)")
    sys.exit(0 if ok == n and n > 0 else 1)


if __name__ == "__main__":
    main()
