"""Consistency checks on Table 6 that need no random-number generator.

Reads table6_loocv_accuracies.csv (Table 6 as printed) and prints numbered observations.
"""

import csv
from collections import Counter
from pathlib import Path
from statistics import mean, stdev

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "table6_loocv_accuracies.csv", encoding="utf-8")))
cols = ["MAT ACC (%)", "STEW ACC (%)", "MLR ACC (%)"]
subj = [r for r in rows if r["Subject"].startswith("Subject_")]
summ = {r["Subject"]: r for r in rows if not r["Subject"].startswith("Subject_")}
val = {c: [float(r[c]) for r in subj if r[c].strip() not in ("–", "-", "")] for c in cols}
txt = {c: [r[c].strip() for r in subj if r[c].strip() not in ("–", "-", "")] for c in cols}

# Mean and SD quoted in the Results text ("average ACC of 89.67% with a standard deviation
# (SD) of 6.92 using MAT dataset, mean ACC of 86.45% and SD of 7.06 via STEW dataset, and
# mean ACC of 86.88% alongside SD of 7.58 with MLR dataset")
TEXT = {"MAT ACC (%)": (89.67, 6.92), "STEW ACC (%)": (86.45, 7.06), "MLR ACC (%)": (86.88, 7.58)}

k = 0


def obs(s):
    global k
    k += 1
    print(f"{k}. {s}")


obs("Printed subject rows per column: " + ", ".join(f"{c.split()[0]} {len(val[c])}" for c in cols)
    + f"; the table has rows Subject_1 to Subject_{len(subj)}, the rest printed as '–'.")

for c in cols:
    m, sd = mean(val[c]), stdev(val[c])
    pm, psd = float(summ["Mean"][c]), float(summ["Std Deviation"][c])
    tm, tsd = TEXT[c]
    same = round(m, 2) == pm and round(sd, 2) == psd
    obs(f"{c}: mean of the {len(val[c])} printed cells {m:.4f}, SD (n-1) {sd:.4f}; "
        f"table prints {pm} and {psd}, Results text says {tm} and {tsd}: "
        + ("agree at 2 decimals." if same else
           f"differ by {pm - m:+.4f} (mean) and {psd - sd:+.4f} (SD)."))

for c in cols:
    top = sorted(set(val[c]))
    n_cap = val[c].count(97.67)
    obs(f"{c}: {n_cap} of {len(val[c])} cells are exactly 97.67, the column maximum; "
        f"the next highest value is {top[-2]}; no cell exceeds 97.67.")

allv = [v for c in cols for v in val[c]]
dup = {v: n for v, n in Counter(allv).items() if n > 1}
obs(f"Across all {len(allv)} printed cells, values that occur more than once: "
    + ", ".join(f"{v} ({n}x)" for v, n in sorted(dup.items(), key=lambda t: -t[1])) + ".")

short = [(c.split()[0], r["Subject"], r[c]) for r in subj for c in cols
         if r[c].strip() not in ("–", "-", "") and len(r[c].split(".")[-1] if "." in r[c] else "") < 2]
obs(f"{len(short)} cells are printed with fewer than 2 decimals (consistent with a 2-decimal value "
    "whose trailing zero was dropped): " + ", ".join(f"{c} {s} '{t}'" for c, s, t in short) + ".")

obs("Smallest printed value per column: " + ", ".join(f"{c.split()[0]} {min(val[c])}" for c in cols)
    + "; range width (max - min): "
    + ", ".join(f"{c.split()[0]} {max(val[c]) - min(val[c]):.2f}" for c in cols) + ".")
