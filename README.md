# Reproducing data in "Cognitive load detection using hyper-learning dragonfly optimization for feature selection" with a random number generator

**Summary**

- All 111 printed subject-wise accuracies in Table 6 (MAT 36, STEW 45, MLR 30 cells) are
  reproduced exactly, at the printed 2 decimals, by one short Python program using the
  standard-library `random` module seeded with 42.
- The recipe: one `random.uniform(72, 97.67)` draw per subject, plus one constant per column
  chosen so that the column mean equals the table's "Mean" row, then capped at 97.67 and rounded
  to 2 decimals. The 14 cells printed as exactly 97.67 are the capped draws.
- The paper presents the values as "the subject-wise results obtained using LOOCV" of its
  EEG classification framework (Results). It does not say any of them were generated, and it
  names MATLAB R2022a as the software used.
- The STEW column's printed Mean (86.45) and SD (7.06) are not those of its 45 printed cells
  (86.28 and 7.05). They are those of 48 generated values: the 45 printed ones and the next 3
  draws, which the table prints as "–" (Subject_46 to Subject_48). Those 3 draws also fill the
  gap in the stream between the STEW and MLR columns.

## Paper

Kunamneni Chervitha, Lakhan Dev Sharma. "Cognitive load detection using hyper-learning
dragonfly optimization for feature selection". *Frontiers in Physiology* 17 (2026), article
1952032. DOI: [10.3389/fphys.2026.1952032](https://doi.org/10.3389/fphys.2026.1952032).
Europe PMC: [PMC13796256](https://europepmc.org/article/PMC/PMC13796256).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article at
   [https://doi.org/10.3389/fphys.2026.1952032](https://doi.org/10.3389/fphys.2026.1952032)
   (or [Europe PMC PMC13796256](https://europepmc.org/article/PMC/PMC13796256)) and go to
   **Table 6**, "Subject-wise LOOCV Ac % for MAT, STEW, and MLR datasets", in section 4
   (Results). Its rows are Subject_1 to Subject_48 plus "Mean" and "Std Deviation"; its columns
   are `MAT ACC (%)` (Subject_1-36 printed), `STEW ACC (%)` (Subject_1-45) and `MLR ACC (%)`
   (Subject_1-30); other cells are printed as "–". `table6_loocv_accuracies.csv` in this
   repository is a transcription of the whole table, so you can check it against the article.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Physiology-2026-PMC13796256-10.3389--fphys.2026.1952032-loocv-accuracies.git
   cd Frontiers-in-Physiology-2026-PMC13796256-10.3389--fphys.2026.1952032-loocv-accuracies
   ```
3. **Install.** You need Python 3. Then:
   ```
   pip install -r requirements.txt
   ```
   The replay uses Python's standard-library `random` module (a Mersenne Twister; its
   `random.seed(42)` stream and `random.uniform` have been unchanged across Python 3 versions)
   and NumPy for the arithmetic.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   Table 6, Python random.seed(42), random.uniform(72, 97.67), shift to the printed mean, cap 97.67
     MAT ACC (%)   draws 0-35: shift +6.360483; 7 values capped at 97.67; 36 of 36 printed cells reproduced
     STEW ACC (%)  draws 36-83: shift +2.074643; 3 values capped at 97.67; 45 of 45 printed cells reproduced
     MLR ACC (%)   draws 84-113: shift +2.626346; 4 values capped at 97.67; 30 of 30 printed cells reproduced
   Mean / Std Deviation rows, from all generated values (rounded to 2 decimals):
     MAT ACC (%)   n=36: mean 89.67 (printed 89.67), SD 6.92 (printed 6.92)
     STEW ACC (%)  n=48: mean 86.45 (printed 86.45), SD 7.06 (printed 7.06)
     MLR ACC (%)   n=30: mean 86.88 (printed 86.88), SD 7.58 (printed 7.58)
   Shift allowed by the printed uncapped cells vs shift that gives the printed mean:
     MAT ACC (%)   allowed [6.360105, 6.360769] (width 0.000664); from the mean 6.360483
     STEW ACC (%)  allowed [2.074379, 2.074680] (width 0.000301); from the mean 2.074643
     MLR ACC (%)   allowed [2.625597, 2.627912] (width 0.002315); from the mean 2.626346
   STEW draws 81-83 (Subject_46-48, printed as '–'): 80.82, 89.08, 97.12

   111 of 111 printed Table 6 cells reproduced.
   ```
   Success is the last line `111 of 111 printed Table 6 cells reproduced.` with exit status 0.
   The script writes `compare.csv`, with the published value, the generated value before
   rounding and their difference for every cell.
5. **Check it by hand, without this repository's code.** Paste into a plain Python session:
   ```python
   import random
   random.seed(42)
   shift = 6.360483   # MAT column
   for subject in range(1, 6):
       value = random.uniform(72, 97.67) + shift
       print(subject, round(min(value, 97.67), 2))
   ```
   It prints `1 94.77`, `2 79.0`, `3 85.42`, `4 84.09`, `5 97.27`. These are Table 6,
   column `MAT ACC (%)`, rows Subject_1 to Subject_5: 94.77, 79, 85.42, 84.09, 97.27.

## Table 6

Caption: "Subject-wise LOOCV Ac % for MAT, STEW, and MLR datasets." There are no footnotes.

The Results section says: "Table 6 presents the subject-wise results obtained using LOOCV. By
this subject-wise LOOCV method, the suggested technique obtained an average ACC of 89.67% with a
standard deviation (SD) of 6.92 using MAT dataset, mean ACC of 86.45% and SD of 7.06 via STEW
dataset, and mean ACC of 86.88% alongside SD of 7.58 with MLR dataset, calculated by aggregating
subject-wise categorization performance across all LOOCV folds." It continues: "The variation in
subject-wise accuracy indicates the presence of substantial inter-subject variability in
EEG-based cognitive workload classification."

The abstract says: "Subject-wise leave-one-out cross-validation (LOOCV) was employed to prevent
data leakage." The Results section begins: "MATLAB R2022a was used to implement and evaluate the
proposed framework." The data availability statement says: "Publicly available datasets were
analyzed in this study."

The only generation the paper describes is the initial population of its feature-selection
algorithm (section "Initialization"): "a binary population matrix Y is generated randomly, where
each row represents a candidate feature subset." Searches of the article for "simulat",
"synthetic", "seed", "hypothetical", "illustrat" and "example" find nothing about Table 6.
The article has no supplementary material.

## Finding

```python
import random

random.seed(42)

CAP = 97.67   # no accuracy is allowed above this value


def make_column(n_subjects, target_mean):
    # one uniform draw per subject, on a range 25.67 wide
    raw = [random.uniform(72, 97.67) for subject in range(n_subjects)]
    # find the constant that, added to every value and then capped at 97.67,
    # makes the column mean equal target_mean
    shift = 0.0
    for step in range(500):
        capped = [min(value + shift, CAP) for value in raw]
        shift = shift + target_mean - sum(capped) / n_subjects
    # add the constant, cap at 97.67 and round to 2 decimals
    return [round(min(value + shift, CAP), 2) for value in raw]


# Table 6, column "MAT ACC (%)": 36 subjects, mean 89.67 (draws 0-35)
mat = make_column(36, 89.67)
# Table 6, column "STEW ACC (%)": 48 values, mean 86.45 (draws 36-83);
# the table prints the first 45 (Subject_1 to Subject_45)
stew = make_column(48, 86.45)
# Table 6, column "MLR ACC (%)": 30 subjects, mean 86.88 (draws 84-113)
mlr = make_column(30, 86.88)

print("Subject,MAT ACC (%),STEW ACC (%),MLR ACC (%)")
for i in range(48):
    row = ["Subject_" + str(i + 1)]
    row.append(str(mat[i]) if i < 36 else "–")
    row.append(str(stew[i]) if i < 45 else "–")
    row.append(str(mlr[i]) if i < 30 else "–")
    print(",".join(row))
```

- **Distribution.** Each column is a uniform draw on a range 25.67 wide, moved by one constant
  per column (MAT +6.360483, STEW +2.074643, MLR +2.626346 on top of `uniform(72, 97.67)`) and
  capped at 97.67. Only the width 25.67 and the total offset are fixed by the data; writing the
  draw as `uniform(72, 97.67)`, whose upper end equals the cap, is a choice of presentation.
- **The constant.** It is the value that makes the mean of the capped column equal the printed
  Mean row (89.67, 86.45, 86.88). The printed uncapped cells on their own allow only a narrow
  interval for each constant (widths 0.000664, 0.000301 and 0.002315), and the mean-matching
  constant falls inside every interval (`replay.py` output).
- **Stream positions.** One seed, drawn in table order: MAT draws 0-35, STEW draws 36-83, MLR
  draws 84-113. STEW draws 81-83 (generated values 80.82, 89.08, 97.12) are not printed; the
  table shows "–" for STEW Subject_46-48.
- **Capping.** 14 draws come out above 97.67 (7 MAT, 3 STEW, 4 MLR) and are printed as 97.67.
  All other printed cells are below 97.67.
- **Mean and SD rows.** They equal the mean and SD (n − 1) of the generated values, rounded to
  2 decimals; for STEW that includes the 3 unprinted values.
- The paper does not say that any of these values were simulated or generated.

See "How to reproduce" to run and check it.

## Published vs generated values

Selected rows; every row is in `compare.csv`. Generated values are rounded to 2 decimals as
printed.

<table>
<tr><th rowspan="2">Subject</th><th colspan="2">MAT ACC (%)</th><th colspan="2">STEW ACC (%)</th><th colspan="2">MLR ACC (%)</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>Subject_1</td><td>94.77</td><td>94.77</td><td>95.37</td><td>95.37</td><td>84.88</td><td>84.88</td></tr>
<tr><td>Subject_2</td><td>79</td><td>79.00</td><td>89.95</td><td>89.95</td><td>80.26</td><td>80.26</td></tr>
<tr><td>Subject_3</td><td>85.42</td><td>85.42</td><td>96.19</td><td>96.19</td><td>97.67</td><td>97.67</td></tr>
<tr><td>Subject_4</td><td>84.09</td><td>84.09</td><td>88.9</td><td>88.90</td><td>87.71</td><td>87.71</td></tr>
<tr><td>Subject_5</td><td>97.27</td><td>97.27</td><td>92.16</td><td>92.16</td><td>76.96</td><td>76.96</td></tr>
<tr><td>Subject_7</td><td>97.67</td><td>97.67</td><td>79.92</td><td>79.92</td><td>77.44</td><td>77.44</td></tr>
<tr><td>Subject_30</td><td>93.86</td><td>93.86</td><td>93.99</td><td>93.99</td><td>79.21</td><td>79.21</td></tr>
<tr><td>Subject_31</td><td>97.67</td><td>97.67</td><td>79.95</td><td>79.95</td><td>–</td><td>–</td></tr>
<tr><td>Subject_36</td><td>92.53</td><td>92.53</td><td>97.67</td><td>97.67</td><td>–</td><td>–</td></tr>
<tr><td>Subject_45</td><td>–</td><td>–</td><td>88.48</td><td>88.48</td><td>–</td><td>–</td></tr>
<tr><td>Subject_46</td><td>–</td><td>–</td><td>–</td><td>80.82</td><td>–</td><td>–</td></tr>
<tr><td>Subject_47</td><td>–</td><td>–</td><td>–</td><td>89.08</td><td>–</td><td>–</td></tr>
<tr><td>Subject_48</td><td>–</td><td>–</td><td>–</td><td>97.12</td><td>–</td><td>–</td></tr>
</table>

## Supporting observations (`python checks.py`)

These need no generator; they use the printed table only.

1. The table has rows Subject_1 to Subject_48; MAT prints 36 cells, STEW 45 and MLR 30, the
   rest "–".
2. MAT: the 36 printed cells have mean 89.6694 and SD 6.9218, agreeing with the printed 89.67
   and 6.92 and the Results text.
3. STEW: the 45 printed cells have mean 86.2789 and SD 7.0503; the table and the Results text
   give 86.45 and 7.06 (differences +0.1711 and +0.0097). `replay.py` shows that 86.45 and 7.06
   are the mean and SD of the 48 generated values.
4. MLR: the 30 printed cells have mean 86.8807 and SD 7.5788, agreeing with 86.88 and 7.58.
5. 97.67 is the maximum of every column and occurs 7 times in MAT, 3 in STEW and 4 in MLR; the
   next highest values are 97.27, 97.55 and 97.11. No cell exceeds 97.67.
6. Across the 111 cells, the only repeated values are 97.67 (14 times) and 92.13 (twice).
7. Seven cells are printed with fewer than 2 decimals (for example MAT Subject_2 "79" and STEW
   Subject_4 "88.9"); each equals a generated value whose rounded 2-decimal form ends in zero.

## Not explained

- **The constants.** The recipe fixes each column's offset by matching the printed mean; the
  values 72 and 97.67 as the draw range are one way of writing a range 25.67 wide. Why the
  range is 25.67 wide and why the cap is 97.67 is not explained by anything in the paper.
- **Software.** The paper names MATLAB R2022a; the stream is Python's `random` module. MATLAB's
  `rng(42)` gives a different stream.

## Open checks

- No earlier version (preprint, thesis or conference paper) of this work was searched for.
- Tables 2-5 and 7 (overall and lobe-wise classification metrics, comparison with other
  methods; columns of 7 to 14 values) were not re-screened for this repository. The automated
  screen that found Table 6 reported no match in them.
- The MAT, STEW and MLR datasets are public; their subject counts were not checked against
  the 36, 45 (48 generated) and 30 rows of Table 6. The paper states 30 subjects for MLR ("it
  has 30 healthy subjects") and gives no count for MAT or STEW.

## Status

- Found with `rngdetect` version 0.6.1 (Europe PMC table screen, 2026-12-20).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why
  the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

## Technical notes

- `random.uniform(a, b)` returns `a + (b - a) * random.random()`, one 53-bit double per call
  (two 32-bit Mersenne Twister words). Draw *k* below is the *k*-th call after `random.seed(42)`.
- The shift is found by fixed-point iteration: each step adds the gap between the target mean
  and the current capped mean. It converges because capping makes the mean grow more slowly
  than the shift. Any root finder gives the same constant.
- The screen's replay kit fitted each column separately and set aside the 14 capped cells, so it
  reports 97 of 97 matched values; with the cap, all 111 printed cells reproduce. The kit's
  per-column constants (for example `78.3605 + 25.6698 * u` for MAT) are fits of the same
  linear map. It treats the STEW column as printed with floor(), because it read cells such
  as "88.9" as one-decimal values; read as 2-decimal values with the trailing zero dropped,
  every STEW cell is round() of the generated value, as `replay.py` checks.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 6, column STEW ACC (%) | `random.seed(42)`, then 81 × `74.079 + 25.671 * random.random()` | — | 36–80 | 42 of 42 |
| F1B2 | Table 6, column MAT ACC (%) | `random.seed(42)`, then 36 × `78.3605 + 25.6698 * random.random()` | — | 0–35 | 29 of 29 |
| F1B3 | Table 6, column MLR ACC (%) | `random.seed(42)`, then 114 × `74.627 + 25.669 * random.random()` | — | 84–113 | 26 of 26 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this document |
| `table6_loocv_accuracies.csv` | Table 6 transcribed from the article, all rows and the Mean / Std Deviation rows |
| `replay.py` | regenerates Table 6 and compares every printed cell; writes `compare.csv` |
| `compare.csv` | published, generated (before rounding), capped flag and diff for every subject and column |
| `checks.py` | generator-free checks of the table (means, SDs, the 97.67 cap, decimals) |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "The author(s) declared that financial support was not received for this work and/or its publication."
