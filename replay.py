"""Regenerate Table 6 of Chervitha and Sharma (2026), "Cognitive load detection using
hyper-learning dragonfly optimization for feature selection", Frontiers in Physiology 17.

Recipe (one program, Python's standard-library `random`, seeded once with 42):
  for each column in table order (MAT 36 subjects, STEW 48, MLR 30):
    draw random.uniform(72, 97.67) once per subject;
    add one constant to the whole column, chosen so that the column mean after capping
      every value at 97.67 equals the mean printed in the table's "Mean" row;
    cap at 97.67 and round to 2 decimals.

Compares every printed cell of Table 6 (table6_loocv_accuracies.csv) with the generated
value, writes compare.csv, and exits non-zero on any mismatch.
"""

import csv
import random
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
LOW, HIGH = 72.0, 97.67          # random.uniform range (width 25.67)
CAP = 97.67                      # every value is capped here
COLUMNS = [                      # (Table 6 column, values drawn, mean printed in the "Mean" row)
    ("MAT ACC (%)", 36, 89.67),
    ("STEW ACC (%)", 48, 86.45),
    ("MLR ACC (%)", 30, 86.88),
]


def shift_to_mean(raw, target):
    """Constant s with mean(min(raw + s, CAP)) == target (fixed-point iteration)."""
    s = 0.0
    for _ in range(500):
        s += target - np.minimum(raw + s, CAP).mean()
    return s


random.seed(42)
gen, info = {}, {}
pos = 0
for name, n, target in COLUMNS:
    raw = np.array([random.uniform(LOW, HIGH) for _ in range(n)])
    s = shift_to_mean(raw, target)
    gen[name] = np.minimum(raw + s, CAP)
    info[name] = (pos, pos + n - 1, s, raw)
    pos += n

# --- published table -----------------------------------------------------------------
rows = list(csv.DictReader(open(HERE / "table6_loocv_accuracies.csv", encoding="utf-8")))
subjects = [r for r in rows if r["Subject"].startswith("Subject_")]
summary = {r["Subject"]: r for r in rows if not r["Subject"].startswith("Subject_")}

out, ok, n_cells = [], 0, 0
per_col = {name: [0, 0] for name, _, _ in COLUMNS}
for i, r in enumerate(subjects):
    line = {"subject": r["Subject"]}
    for name, n, _ in COLUMNS:
        key = name.split()[0]
        txt = r[name].strip()
        g = float(gen[name][i]) if i < n else None
        printed = txt not in ("–", "-", "")
        line[f"{key}_published"] = txt if printed else ""
        line[f"{key}_generated"] = "" if g is None else repr(g)
        line[f"{key}_capped"] = "" if g is None else ("yes" if g == CAP else "no")
        if printed and g is not None:
            d = float(txt) - g
            line[f"{key}_diff"] = "0" if d == 0 else f"{d:.2e}"
            hit = round(g, 2) == float(txt)
            ok += hit
            n_cells += 1
            per_col[name][0] += hit
            per_col[name][1] += 1
        else:
            line[f"{key}_diff"] = ""
            if printed:            # printed but nothing generated for this row
                n_cells += 1
                per_col[name][1] += 1
    out.append(line)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print("Table 6, Python random.seed(42), random.uniform(72, 97.67), shift to the printed mean, cap 97.67")
for name, n, target in COLUMNS:
    a, b, s, raw = info[name]
    capped = int((gen[name] == CAP).sum())
    print(f"  {name:13s} draws {a}-{b}: shift {s:+.6f}; {capped} values capped at 97.67; "
          f"{per_col[name][0]} of {per_col[name][1]} printed cells reproduced")

# The Mean and SD rows, recomputed from all generated values (including unprinted rows)
print("Mean / Std Deviation rows, from all generated values (rounded to 2 decimals):")
for name, n, _ in COLUMNS:
    v = np.round(gen[name], 2)
    print(f"  {name:13s} n={n}: mean {v.mean():.2f} (printed {summary['Mean'][name]}), "
          f"SD {v.std(ddof=1):.2f} (printed {summary['Std Deviation'][name]})")
# How tightly the printed cells pin the shift: every uncapped printed cell must lie within
# 0.005 of raw + shift, which leaves a narrow interval for the shift of each column.
print("Shift allowed by the printed uncapped cells vs shift that gives the printed mean:")
for name, n, _ in COLUMNS:
    a, b, s, raw = info[name]
    pub = np.array([float(r[name]) if r[name].strip() not in ("–", "-") else np.nan
                    for r in subjects[:n]])
    m = (pub < CAP) & ~np.isnan(pub)
    lo, hi = np.max(pub[m] - 0.005 - raw[m]), np.min(pub[m] + 0.005 - raw[m])
    print(f"  {name:13s} allowed [{lo:.6f}, {hi:.6f}] (width {hi - lo:.6f}); from the mean {s:.6f}")
print(f"STEW draws 81-83 (Subject_46-48, printed as '–'): "
      + ", ".join(f"{x:.2f}" for x in np.round(gen['STEW ACC (%)'][45:], 2)))

print(f"\n{ok} of {n_cells} printed Table 6 cells reproduced.")
sys.exit(0 if ok == n_cells else 1)
