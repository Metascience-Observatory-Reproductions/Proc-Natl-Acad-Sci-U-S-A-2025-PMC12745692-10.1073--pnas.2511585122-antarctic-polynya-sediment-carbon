# Reproducing data in "Warming substantially amplifies Antarctic coastal polynyas as key carbon sinks" with a random number generator

**Summary**

- All **2,708 published values** in the columns `Fmar_sd` and `Fterr_sd` of Supplementary Data 3 (1,354 rows × 2) are reproduced exactly, at their 8 printed decimals, by R's `set.seed(123); runif(., 0.08, 0.18)`.
- The two columns are consecutive stretches of one stream: in every row, `Fterr_sd` is the draw 1,500 positions after the row's `Fmar_sd` draw.
- The paper never mentions these two columns. It describes the marine/terrestrial organic-carbon fractions as derived with an end-member mixing model and "the Bayesian model MixSIAR", and says nothing about assumed or generated uncertainties.
- Supporting observation: `Fmar + Fterr = 1` in every row, so the two standard deviations should be equal; they differ in all 1,354 rows, are flat on 0.08–0.18, and are unrelated to any other column.

## Paper

Zhou C., Liu M., Rosenheim B. E., Bianchi T. S., Zhang N. H., Cai X., Zhang Q., Wang X. "Warming substantially amplifies Antarctic coastal polynyas as key carbon sinks." *Proceedings of the National Academy of Sciences* 2025; 122(51): e2511585122.
[doi:10.1073/pnas.2511585122](https://doi.org/10.1073/pnas.2511585122) · [Europe PMC](https://europepmc.org/article/PMC/PMC12745692).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

Supplementary Data 3 (`pnas.2511585122.sd03-original-v1.xlsx`, one sheet) is the paper's sediment database: 2,012 rows and 23 columns (core ID, depth, age, OC%, Corg/Ntot, δ13C, grain size, …, `Fmar`, `Fterr`, `Fmar_sd`, `Fterr_sd`). `sd03.csv` is the whole sheet, transcribed with the paper's column names plus `sheet_row` (the Excel row).

- The main text describes it: "We collected 86 sediment cores and 271 surface sediment samples (Fig. 1B and Datasets S2 and S3), encompassing biogeochemical data from 3,050 subsamples (Dataset S3)." (Results and Discussion, *Antarctic Coastal Polynya Sediment Database*)
- Methods, *Stable Isotope Measurements and Source Apportionment*: "We used the Bayesian model MixSIAR (120–122), which is implemented as an open-source R package, to derive probabilistic estimates of the proportional contributions of different OC sources to sediment samples." The same section gives the end-members: Corg/Ntot of 12.8 ± 2.0 (terrestrial) and 5.6 ± 2.0 (marine).
- Results: "An end-member mixing model based on Corg/Ntot ratios (Materials and Methods) indicates that the marine-derived OC fraction increased from 32 to 69% over the Holocene (SI Appendix, Fig. S4)."
- Data availability: "All data generated in this study, including experimental results, are available within the article and its supplementary information files. No original code was generated for this study."

The sheet has no caption or legend. The article does not name `Fmar_sd` or `Fterr_sd`; their names suggest the standard deviations of `Fmar` and `Fterr`. Searching the article for *simulat*, *random*, *synthetic*, *seed*, *hypothetical*, *illustrat* and *Monte Carlo* finds nothing about these values.

## Finding

```r
set.seed(123)
Fmar_sd  <- runif(1500, 0.08, 0.18)    # stream positions    0-1499
Fterr_sd <- runif(1500, 0.08, 0.18)    # the next 1500 draws, positions 1500-2999
# each sheet row with values holds Fmar_sd[p] and Fterr_sd[p] for one position p; printed to 8 decimals
```

- **All 2,708 values** (1,354 rows with values in both columns) equal the draw rounded to 8 decimals. The 658 other rows are empty in both columns.
- **Range and distribution.** Both columns lie in 0.080–0.180 and look uniform (check 4).
- **Stream positions.** Row order is not stream order. The rows form 26 stretches of consecutive positions: the first covers sheet rows 2–922 (657 rows, positions 0–656), and the last three (sheet rows 1972–2013, core DG12-04) restart at positions 1435, 646 and 586. `replay.py` lists the stretches (`RUNS`). 183 of the 1,500 positions are used by no row, and 37 are used twice (check 6).
- **The row-to-position assignment was found by matching**, not given by the paper. A chance match to 8 decimals has probability about 1.5 × 10⁻⁴ per value (check 8). `Fterr_sd` has no extra freedom: its position is the `Fmar_sd` position + 1,500 in all 1,354 rows.
- **Derived columns.** `Fmar` and `Fterr` are not generator output (check 2).
- The paper does not say these values were simulated, assumed or randomly generated.

`python replay.py` (NumPy only, reimplements R's seeding) and `Rscript replay.R` regenerate every cell and exit non-zero on a mismatch. `replay.py` writes `compare.csv` and prints:

    2708 of 2708 published cells reproduced exactly (Fmar_sd and Fterr_sd, 8 decimals)

`replay.R` prints `2708 of 2708 published cells reproduced in R (Fmar_sd and Fterr_sd, 8 decimals)`.

## Published vs generated values

First and last rows of selected stretches, from `compare.csv` (generated values rounded to the 8 printed decimals; `compare.csv` holds the exact draws and differences for all 1,354 rows).

<table>
<tr><th rowspan="2">sheet row</th><th rowspan="2">Core ID</th><th rowspan="2">stream position</th><th colspan="2">Fmar_sd</th><th colspan="2">Fterr_sd</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>2</td><td>11GC03</td><td>0</td><td>0.10875775</td><td>0.10875775</td><td>0.17380283</td><td>0.17380283</td></tr>
<tr><td>3</td><td>11GC03</td><td>1</td><td>0.15883051</td><td>0.15883051</td><td>0.17880033</td><td>0.17880033</td></tr>
<tr><td>4</td><td>11GC03</td><td>2</td><td>0.12089769</td><td>0.12089769</td><td>0.12563196</td><td>0.12563196</td></tr>
<tr><td>5</td><td>11GC03</td><td>3</td><td>0.16830174</td><td>0.16830174</td><td>0.10306149</td><td>0.10306149</td></tr>
<tr><td>6</td><td>11GC03</td><td>4</td><td>0.17404673</td><td>0.17404673</td><td>0.14954893</td><td>0.14954893</td></tr>
<tr><td>921</td><td>JR104-GC359</td><td>655</td><td>0.16574474</td><td>0.16574474</td><td>0.11022178</td><td>0.11022178</td></tr>
<tr><td>922</td><td>JR104-GC359</td><td>656</td><td>0.17091465</td><td>0.17091465</td><td>0.12579658</td><td>0.12579658</td></tr>
<tr><td>925</td><td>JR104-GC360</td><td>659</td><td>0.11505448</td><td>0.11505448</td><td>0.12023222</td><td>0.12023222</td></tr>
<tr><td>926</td><td>JR104-GC360</td><td>660</td><td>0.16455561</td><td>0.16455561</td><td>0.17716128</td><td>0.17716128</td></tr>
<tr><td>1203</td><td>PG1161</td><td>937</td><td>0.16731514</td><td>0.16731514</td><td>0.147577</td><td>0.14757700</td></tr>
<tr><td>1913</td><td>DG12-01</td><td>1441</td><td>0.14127659</td><td>0.14127659</td><td>0.16622854</td><td>0.16622854</td></tr>
<tr><td>1914</td><td>DG12-01</td><td>1442</td><td>0.08419668</td><td>0.08419668</td><td>0.08935635</td><td>0.08935635</td></tr>
<tr><td>1972</td><td>DG12-04</td><td>1435</td><td>0.11815897</td><td>0.11815897</td><td>0.11663279</td><td>0.11663279</td></tr>
<tr><td>1973</td><td>DG12-04</td><td>1436</td><td>0.14455156</td><td>0.14455156</td><td>0.13681364</td><td>0.13681364</td></tr>
<tr><td>1990</td><td>DG12-04</td><td>1453</td><td>0.09164929</td><td>0.09164929</td><td>0.09958692</td><td>0.09958692</td></tr>
<tr><td>1991</td><td>DG12-04</td><td>646</td><td>0.15456362</td><td>0.15456362</td><td>0.10801481</td><td>0.10801481</td></tr>
<tr><td>2010</td><td>DG12-04</td><td>665</td><td>0.08749568</td><td>0.08749568</td><td>0.17965163</td><td>0.17965163</td></tr>
<tr><td>2011</td><td>DG12-04</td><td>586</td><td>0.10818117</td><td>0.10818117</td><td>0.11971109</td><td>0.11971109</td></tr>
<tr><td>2012</td><td>DG12-04</td><td>587</td><td>0.14667052</td><td>0.14667052</td><td>0.17904303</td><td>0.17904303</td></tr>
<tr><td>2013</td><td>DG12-04</td><td>588</td><td>0.17773836</td><td>0.17773836</td><td>0.14787088</td><td>0.14787088</td></tr>
</table>

## Supporting observations

`python checks.py` prints all of these (no generator needed apart from the stretch list in `replay.py`).

1. **The sheet.** 2,012 data rows and 73 core IDs; 1,354 rows (44 cores) have `Fmar`, `Fterr`, `Fmar_sd` and `Fterr_sd`, and 1,354 rows have Corg/Ntot, the same rows.
2. **The fractions are a straight line of Corg/Ntot, not a MixSIAR output.** `Fmar + Fterr = 1` exactly in all 1,354 rows, and in every one `Fmar = clip((15 − Corg/Ntot)/11, 0, 1)` exactly (maximum difference 0). That is a line between Corg/Ntot = 4 and 15; the Methods give 5.6 ± 2.0 and 12.8 ± 2.0, which would differ from the sheet's `Fmar` in 1,209 of 1,354 rows. `Fmar` is 0 in 103 rows and 1 in 42.
3. **Two end-member fractions that sum to 1 have unequal spreads.** `Fmar_sd` and `Fterr_sd` are equal in 0 of 1,354 rows (median difference 0.030), although for two sources that sum to 1 the two standard deviations are identical.
4. **Flat and unrelated.** `Fmar_sd` has mean 0.1299 and sd 0.0285, `Fterr_sd` 0.1302 and 0.0290 (uniform on 0.08–0.18: 0.1300, 0.0289); Kolmogorov–Smirnov p = 0.81 and 0.91. Their correlations with `Fmar`, Corg/Ntot and age are all within ±0.09, and with each other −0.008.
5. **Fractions at their bounds still have spread.** In the 145 rows where `Fmar` is exactly 0 or 1, `Fmar_sd` runs 0.080–0.180 and `Fterr_sd` 0.082–0.180.
6. **Shared draws.** 1,354 rows use 1,317 distinct positions of the first 1,500. In the 37 shared positions, the second row is always in core DG12-04 (sheet rows 1972–2013) and the first is in Co1011, JR104-GC358, JR104-GC359, JR104-GC360 or DG12-01 (3, 7, 4, 5 and 18 positions); the two rows then hold identical `Fmar_sd` and `Fterr_sd`.
7. **Counts.** The text says 3,050 subsamples; the sheet has 2,012 rows, 73 core IDs, and 1,354 rows (44 cores) with fractions.
8. **Chance level.** About 1.5 × 10⁻⁴ per value, as above.
9. **Fmar by age.** Mean `Fmar` runs from 0.630 (0–1 kyr BP) to 0.483 (>12 kyr BP). The text's "32 to 69%" refers to the paper's SI Fig. S4, which was not checked.

## Not explained

- Why the sheet's standard deviations are generator output: the paper does not define them, and the sheet gives no source. Possible explanations include placeholder values, an assumed uncertainty, or values meant to be replaced.
- Why 183 stream positions are unused and why DG12-04 reuses 37 positions of other cores.
- Why `Fmar` follows a 4–15 line rather than the quoted end-members or MixSIAR, and whether MixSIAR was run.
- The other 20 columns. The corpus screen (GPU, deep matching; `screen/corpus_screen_run_meta.json`) tested 1,775 sequences of this sheet and filed only the blocks of `Fmar_sd` and `Fterr_sd`. A CPU rerun on the other 20 columns (`screen/cpu_rerun_other_20_columns.json`, input `screen/sd03_other_columns.csv`) found no hit, but it hit its 600 s limit, so it is incomplete. No other column is claimed to match a generator; `Fmar` and `Fterr` are explained by Corg/Ntot (check 2).
- The 658 rows without fractions or standard deviations (empty cells).
- The gap between 3,050 subsamples in the text and 2,012 rows in the sheet.

## Open checks

- SI Appendix (Appendix 01, PDF) and Datasets S1 and S2 were not read; whether `Fmar_sd` or `Fterr_sd` appears in SI Fig. S4 or elsewhere is unchecked.
- No earlier version (thesis, preprint) was searched for.
- The authors' R script is not available ("No original code was generated for this study").

## Technical notes

- R's `set.seed(123)` scrambles the seed with the linear congruential generator `s ← 69069·s + 1` (50 warm-up steps, then 625 steps; the last 624 words are the Mersenne Twister state). `runif` is each 32-bit output × 2⁻³², and `runif(n, a, b)` is `a + (b − a)·u`. `replay.py` does this with NumPy's `MT19937`.
- The stream positions in this README count draws from 0. The two columns use positions 0–1499 and 1500–2999 of a single 3,000-draw stream.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## Related reproductions

- [Nature-Communications-2025-PMC11842605-10.1038--s41467-025-57085-1-sediment-core-isotopes](https://github.com/Metascience-Observatory-Reproductions/Nature-Communications-2025-PMC11842605-10.1038--s41467-025-57085-1-sediment-core-isotopes): Zhou C., Liu M., Mason R. P., et al. "Warming-induced retreat of West Antarctic glaciers weakened carbon sequestration ability but increased mercury enrichment." *Nature Communications* 2025; 16: 1831. Shared authors: Chengzhen Zhou, Maodian Liu, Nikki H. Zhang, Thomas S. Bianchi, Qianru Zhang and Xuejun Wang (confirmed by a shared ORCID iD and the Peking University affiliation). That repository reports isotope cells of Ross Sea cores equal to R's `set.seed(123)` `runif` stream rescaled; here the same seed and generator account for two uncertainty columns.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | pnas.2511585122.sd03-original-v1.xlsx [Supplementary Data 3], column 'Fmar_sd' | — (R's generator) | R: `set.seed(123)`, then `runif(657, 0.08, 0.18)` | 0–656 | 657 of 657 |
| F1B2 | pnas.2511585122.sd03-original-v1.xlsx [Supplementary Data 3], column 'Fterr_sd' | — (R's generator) | R: `set.seed(123)`, then `runif(2157, 0.08, 0.18)` | 1500–2156 | 657 of 657 |
| F1B3 | pnas.2511585122.sd03-original-v1.xlsx [Supplementary Data 3], column 'Fmar_sd' | — (R's generator) | R: `set.seed(123)`, then `runif(1443, 0.08, 0.18)` | 1282–1442 | 161 of 161 |
| F1B4 | pnas.2511585122.sd03-original-v1.xlsx [Supplementary Data 3], column 'Fterr_sd' | — (R's generator) | R: `set.seed(123)`, then `runif(2943, 0.08, 0.18)` | 2782–2942 | 161 of 161 |
| F1B5 | pnas.2511585122.sd03-original-v1.xlsx [Supplementary Data 3], column 'Fmar_sd' | — (R's generator) | R: `set.seed(123)`, then `runif(924, 0.08, 0.18)` | 765–923 | 159 of 159 |
| F1B6 | pnas.2511585122.sd03-original-v1.xlsx [Supplementary Data 3], column 'Fterr_sd' | — (R's generator) | R: `set.seed(123)`, then `runif(2424, 0.08, 0.18)` | 2265–2423 | 159 of 159 |
| F1B7 | pnas.2511585122.sd03-original-v1.xlsx [Supplementary Data 3], column 'Fmar_sd' | — (R's generator) | R: `set.seed(123)`, then `runif(751, 0.08, 0.18)` | 674–750 | 77 of 77 |
| F1B8 | pnas.2511585122.sd03-original-v1.xlsx [Supplementary Data 3], column 'Fterr_sd' | — (R's generator) | R: `set.seed(123)`, then `runif(2251, 0.08, 0.18)` | 2174–2250 | 77 of 77 |
| F1B9 | pnas.2511585122.sd03-original-v1.xlsx [Supplementary Data 3], column 'Fmar_sd' | — (R's generator) | R: `set.seed(123)`, then `runif(1500, 0.08, 0.18)` | 1444–1499 | 56 of 56 |
| F1B10 | pnas.2511585122.sd03-original-v1.xlsx [Supplementary Data 3], column 'Fterr_sd' | — (R's generator) | R: `set.seed(123)`, then `runif(3000, 0.08, 0.18)` | 2944–2999 | 56 of 56 |
| F1B11 | pnas.2511585122.sd03-original-v1.xlsx [Supplementary Data 3], column 'Fmar_sd' | — (R's generator) | R: `set.seed(123)`, then `runif(1019, 0.08, 0.18)` | 977–1018 | 42 of 42 |
| F1B12 | pnas.2511585122.sd03-original-v1.xlsx [Supplementary Data 3], column 'Fterr_sd' | — (R's generator) | R: `set.seed(123)`, then `runif(2519, 0.08, 0.18)` | 2477–2518 | 42 of 42 |
| F1B13 | pnas.2511585122.sd03-original-v1.xlsx [Supplementary Data 3], column 'Fmar_sd' | — (R's generator) | R: `set.seed(123)`, then `runif(1128, 0.08, 0.18)` | 1088–1127 | 40 of 40 |
| F1B14 | pnas.2511585122.sd03-original-v1.xlsx [Supplementary Data 3], column 'Fterr_sd' | — (R's generator) | R: `set.seed(123)`, then `runif(2628, 0.08, 0.18)` | 2588–2627 | 40 of 40 |
| F1B15 | pnas.2511585122.sd03-original-v1.xlsx [Supplementary Data 3], column 'Fmar_sd' | — (R's generator) | R: `set.seed(123)`, then `runif(1051, 0.08, 0.18)` | 1020–1050 | 31 of 31 |
| F1B16 | pnas.2511585122.sd03-original-v1.xlsx [Supplementary Data 3], column 'Fterr_sd' | — (R's generator) | R: `set.seed(123)`, then `runif(2551, 0.08, 0.18)` | 2520–2550 | 31 of 31 |
| F1B17 | pnas.2511585122.sd03-original-v1.xlsx [Supplementary Data 3], column 'Fmar_sd' | — (R's generator) | R: `set.seed(123)`, then `runif(976, 0.08, 0.18)` | 956–975 | 20 of 20 |
| F1B18 | pnas.2511585122.sd03-original-v1.xlsx [Supplementary Data 3], column 'Fmar_sd' | — (R's generator) | R: `set.seed(123)`, then `runif(666, 0.08, 0.18)` | 646–665 | 20 of 20 |
| F1B19 | pnas.2511585122.sd03-original-v1.xlsx [Supplementary Data 3], column 'Fterr_sd' | — (R's generator) | R: `set.seed(123)`, then `runif(2476, 0.08, 0.18)` | 2456–2475 | 20 of 20 |
| F1B20 | pnas.2511585122.sd03-original-v1.xlsx [Supplementary Data 3], column 'Fterr_sd' | — (R's generator) | R: `set.seed(123)`, then `runif(2166, 0.08, 0.18)` | 2146–2165 | 20 of 20 |
| F1B21 | pnas.2511585122.sd03-original-v1.xlsx [Supplementary Data 3], column 'Fmar_sd' | — (R's generator) | R: `set.seed(123)`, then `runif(1454, 0.08, 0.18)` | 1435–1453 | 19 of 19 |
| F1B22 | pnas.2511585122.sd03-original-v1.xlsx [Supplementary Data 3], column 'Fterr_sd' | — (R's generator) | R: `set.seed(123)`, then `runif(2954, 0.08, 0.18)` | 2935–2953 | 19 of 19 |
| F1B23 | pnas.2511585122.sd03-original-v1.xlsx [Supplementary Data 3], column 'Fterr_sd' | — (R's generator) | R: `set.seed(123)`, then `runif(2572, 0.08, 0.18)` | 2555–2571 | 17 of 17 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py` and `replay.R`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `sd03.csv` | Supplementary Data 3, all 2,012 rows and 23 columns, with `sheet_row` |
| `replay.py` | regenerates `Fmar_sd` and `Fterr_sd` with NumPy and compares every cell; writes `compare.csv` |
| `replay.R` | the same recipe in base R |
| `compare.csv` | published, generated (exact) and difference for all 1,354 rows |
| `checks.py` | the supporting observations, no generator needed |
| `transcribe.py` | rebuilds `sd03.csv` from the workbook in `sources/` (not needed to run the replay) |
| `screen/` | saved `rngdetect screen` output: the corpus screen's metadata and findings, and the incomplete CPU rerun on the other 20 columns |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.R`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
Rscript replay.R
cd rngdetect_replay_kit && python replay.py && Rscript replay.R
```

**Funding stated** (Acknowledgements). "This study was funded by the National Natural Science Foundation of China (Grant Nos. 42476127, 42577530, and 42521004), Science and Technology Projects of Xizang Autonomous Region, China (XZ202501ZY0091), China Postdoctoral Science Foundation (2022M720005), and Beijing Natural Science Foundation (8244068) and supported by the High-Performance Computing Platform of Peking University. The OSU-MGR NSF Grant number is OCE-1558679. M.L. was also supported by the Fundamental Research Funds for the Central Universities (7100604874), Laboratory for Earth Surface Processes, Ministry of Education, Peking University. C.Z. also acknowledges support from Peking University-BHP Carbon and Climate Wei-Ming PhD Scholars (WM202409)."
