"""Builds the supplementary table of confirmatory tests and the figures of the paper.

Every number below is copied from the RESULT.md / run.log file of the experiment named in the row.
`sd` is the standard deviation of the permutation distribution; where the experiment log did not keep it,
it is None and a binomial approximation sqrt(e(1-e)/n) is used and flagged in the table.
"""
import csv
import json
import math
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

# system, experiment, test, n, observed, expected, sd, p, threshold
T = [
    ("Jyotish", 1, "Death, major period of a maraka (OGDB holdout)", 2793, 0.3709, 0.3669, None, 0.3116, 0.05),
    ("Jyotish", 2, "Appointment, sub-period of 10th lord or occupant (OGDB holdout)", 4517, 0.1999, 0.2015, None, 0.5893, 0.0167),
    ("Jyotish", 3, "Marriage, sub-period of 7th lord or occupant (OGDB holdout)", 501, 0.2036, 0.1890, None, 0.2096, 0.0167),
    ("Jyotish", 4, "Childbirth, sub-period of 5th lord, occupant or Jupiter (OGDB holdout)", 704, 0.2798, 0.2800, None, 0.5131, 0.0167),
    ("Jyotish", 8, "Death, sub-period of a maraka (ADB holdout)", 7014, 0.3564, 0.3551, None, 0.4115, 0.025),
    ("Jyotish", 8, "Marriage, major period of 7th lord or occupant (ADB holdout)", 1280, 0.2125, 0.1982, None, 0.0586, 0.025),
    ("Jyotish", 10, "Marriage, Venus period, Venus unafflicted (ADB; exploratory)", 2589, 0.2858, 0.2823, None, 0.3462, 0.05),
    ("Jyotish", 11, "Marriage, major period of 7th lord or occupant (new OGDB people)", 899, 0.2136, 0.2042, None, 0.2049, 0.05),
    ("Jyotish", 9, "Marriage, major-period lord rules D9 ascendant or its 7th (minute-precise ADB)", 914, 0.2440, 0.2223, 0.0115, 0.0343, 0.0083),
    ("Jyotish", 9, "Marriage, sub-period lord rules D9 ascendant or its 7th (minute-precise ADB)", 914, 0.2407, 0.2450, 0.0141, 0.6301, 0.0083),
    ("Jyotish", 9, "Childbirth, major-period lord rules D7 ascendant or its 5th (minute-precise ADB)", 649, 0.2327, 0.2233, 0.0158, 0.2880, 0.0083),
    ("Jyotish", 9, "Childbirth, sub-period lord rules D7 ascendant or its 5th (minute-precise ADB)", 649, 0.2357, 0.2457, 0.0163, 0.7447, 0.0083),
    ("Jyotish", 9, "Job or status, major-period lord rules 10th from D10 ascendant (minute-precise ADB)", 354, 0.1384, 0.1145, 0.0183, 0.1129, 0.0083),
    ("Jyotish", 9, "Job or status, sub-period lord rules 10th from D10 ascendant (minute-precise ADB)", 354, 0.1130, 0.1222, 0.0175, 0.7255, 0.0083),
    ("Jyotish", 14, "Hardship during Sade Sati", 6073, 0.2597, 0.2500, 0.0073, 0.0967, 0.025),
    ("Jyotish", 14, "Death during Sade Sati", 23556, 0.2476, 0.2497, 0.0028, 0.7733, 0.025),
    ("Gauquelin, independent", 13, "Mars in key sectors, athletes", 7591, 0.1711, 0.1745, 0.0042, 0.7871, 0.0083),
    ("Gauquelin, independent", 13, "Mars in key sectors, military", 3101, 0.1835, 0.1745, 0.0067, 0.0951, 0.0083),
    ("Gauquelin, independent", 13, "Jupiter in key sectors, actors", 7550, 0.1617, 0.1670, 0.0043, 0.8924, 0.0083),
    ("Gauquelin, independent", 13, "Jupiter in key sectors, politicians", 7194, 0.1640, 0.1669, 0.0044, 0.7500, 0.0083),
    ("Gauquelin, independent", 13, "Saturn in key sectors, scientists", 1611, 0.1670, 0.1667, 0.0091, 0.4903, 0.0083),
    ("Gauquelin, independent", 13, "Moon in key sectors, writers", 11225, 0.1618, 0.1671, 0.0035, 0.9367, 0.0083),
    ("Four Pillars, annual", 15, "Marriage, year carries spouse star", 4336, 0.3526, 0.3642, 0.0072, 0.9494, 0.0083),
    ("Four Pillars, annual", 15, "Marriage, year branch combines with day branch", 4336, 0.0879, 0.0834, 0.0042, 0.1522, 0.0083),
    ("Four Pillars, annual", 15, "Marriage, year branch clashes with day branch", 4336, 0.0846, 0.0834, 0.0042, 0.4000, 0.0083),
    ("Four Pillars, annual", 15, "Hardship, year branch clashes with day branch", 6073, 0.0879, 0.0833, 0.0040, 0.1236, 0.0083),
    ("Four Pillars, annual", 15, "Death, year branch clashes with day branch", 23556, 0.0810, 0.0833, 0.0018, 0.9007, 0.0083),
    ("Four Pillars, annual", 15, "Hardship or death, stem and branch both clash", 29579, 0.0163, 0.0166, 0.0008, 0.6863, 0.0083),
    ("Four Pillars, luck pillar", 16, "Marriage, pillar carries spouse star", 4336, 0.3510, 0.3572, 0.0058, 0.8645, 0.0083),
    ("Four Pillars, luck pillar", 16, "Marriage, pillar branch combines with day branch", 4336, 0.0833, 0.0856, 0.0036, 0.7506, 0.0083),
    ("Four Pillars, luck pillar", 16, "Marriage, pillar branch clashes with day branch", 4336, 0.0754, 0.0809, 0.0035, 0.9456, 0.0083),
    ("Four Pillars, luck pillar", 16, "Hardship, pillar branch clashes with day branch", 6070, 0.0824, 0.0828, 0.0048, 0.5249, 0.0083),
    ("Four Pillars, luck pillar", 16, "Death, pillar branch clashes with day branch", 23551, 0.0847, 0.0834, 0.0017, 0.2308, 0.0083),
    ("Four Pillars, luck pillar", 16, "Hardship or death, stem and branch both clash", 29567, 0.0175, 0.0164, 0.0008, 0.1124, 0.0083),
    ("Numerology", 17, "Marriage, personal year 2 or 6", 4322, 0.2323, 0.2222, 0.0064, 0.0592, 0.005),
    ("Numerology", 17, "Death, personal year 9", 23445, 0.1129, 0.1110, 0.0021, 0.1835, 0.005),
    ("Numerology", 17, "Hardship, personal year 9", 6050, 0.1096, 0.1111, 0.0045, 0.6284, 0.005),
    ("Numerology", 17, "New job or status, personal year 1 or 8", 1673, 0.2194, 0.2218, 0.0102, 0.6040, 0.005),
    ("Numerology", 17, "Prize, personal year 8", 1494, 0.0897, 0.1111, 0.0085, 0.9967, 0.005),
    ("Numerology", 17, "Childbirth, personal year 3 or 6", 1695, 0.2106, 0.2224, 0.0098, 0.8898, 0.005),
    ("Numerology", 17, "Politicians, life path 1", 8062, 0.1123, 0.1111, 0.0035, 0.3710, 0.005),
    ("Numerology", 17, "Actors, life path 3", 8596, 0.1104, 0.1111, 0.0034, 0.5863, 0.005),
    ("Numerology", 17, "Scientists, life path 7", 2921, 0.1099, 0.1109, 0.0058, 0.5799, 0.005),
    ("Numerology", 17, "Business people, life path 8", 4778, 0.1116, 0.1110, 0.0044, 0.4603, 0.005),
    ("Nine Star Ki", 18, "Marriage, palace 4 or 7", 4336, 0.2184, 0.2141, 0.0040, 0.1458, 0.01),
    ("Nine Star Ki", 18, "Death, palace 1 or 5", 23556, 0.2215, 0.2231, 0.0018, 0.8131, 0.01),
    ("Nine Star Ki", 18, "Hardship, palace 1 or 5", 6073, 0.2238, 0.2284, 0.0038, 0.8937, 0.01),
    ("Nine Star Ki", 18, "New job or status, palace 3 or 6", 1685, 0.2214, 0.2290, 0.0066, 0.8842, 0.01),
    ("Nine Star Ki", 18, "Prize, palace 9", 1498, 0.1021, 0.1062, 0.0053, 0.7949, 0.01),
    ("Western", 19, "Marriage, Jupiter near natal Venus or descendant", 4336, 0.0830, 0.0866, 0.0042, 0.8104, 0.0056),
    ("Western", 19, "Death, Saturn hard aspect to Sun or Moon", 23556, 0.2122, 0.2096, 0.0026, 0.1570, 0.0056),
    ("Western", 19, "Hardship, Saturn hard aspect to Sun or Moon", 6073, 0.2085, 0.2098, 0.0057, 0.5936, 0.0056),
    ("Western", 19, "New job or status, Jupiter near midheaven or Sun", 1685, 0.0944, 0.0862, 0.0069, 0.1290, 0.0056),
    ("Western", 19, "Prize, Jupiter near midheaven or Sun", 1498, 0.0968, 0.0865, 0.0075, 0.0973, 0.0056),
    ("Western", 19, "Athletes, Mars in 1st or 10th house", 9047, 0.1721, 0.1723, 0.0039, 0.5266, 0.0056),
    ("Western", 19, "Military, Mars in 1st or 10th house", 3913, 0.1722, 0.1738, 0.0060, 0.6104, 0.0056),
    ("Western", 19, "Politicians, Jupiter in 1st or 10th house", 8062, 0.1693, 0.1681, 0.0041, 0.3905, 0.0056),
    ("Western", 19, "Scientists, Saturn in 1st or 10th house", 2921, 0.1630, 0.1672, 0.0068, 0.7401, 0.0056),
]
GAUQUELIN = [  # label, n, observed, expected, sd  (Gauquelin's own series, comparison only)
    ("Mars, athletes (series A1)", 2087, 0.2070, 0.1713, 0.0080), ("Mars, military (A3)", 3024, 0.1915, 0.1747, 0.0068),
    ("Jupiter, actors and politicians (A5)", 2338, 0.1942, 0.1671, 0.0077),
    ("Saturn, scientists and physicians (A2)", 3641, 0.1884, 0.1645, 0.0061), ("Moon, writers (A6)", 1976, 0.1943, 0.1673, 0.0083)]

rows = []
for system, exp, test, n, o, e, sd, p, thr in T:
    approx = sd is None
    s = math.sqrt(e * (1 - e) / n) if approx else sd
    rows.append(dict(system=system, experiment=exp, test=test, n=n, observed=o, expected=e, difference=round(o - e, 4),
                     sd=round(s, 4), sd_source="binomial approximation" if approx else "permutation",
                     ci95_low=round(o - e - 1.96 * s, 4), ci95_high=round(o - e + 1.96 * s, 4),
                     relative_rate=round(o / e, 3), p_one_sided=p, threshold=thr, passed=p < thr))
with open(os.path.join(HERE, "supplement_tests.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
print("confirmatory tests:", len(rows), "| passed:", sum(r["passed"] for r in rows),
      "| differences > 0:", sum(r["difference"] > 0 for r in rows),
      "| one-sided p < 0.05:", sum(r["p_one_sided"] < 0.05 for r in rows),
      "| sum of family-wise thresholds (expected false positives if all null):", round(sum(r["threshold"] for r in rows), 3))
print("largest |difference/sd|:", max(rows, key=lambda r: abs(r["difference"]) / r["sd"])["test"],
      round(max(abs(r["difference"]) / r["sd"] for r in rows), 2))
zs = [r["difference"] / r["sd"] for r in rows]
ps = sorted(r["p_one_sided"] for r in rows)
print("p < 0.10:", sum(v < 0.10 for v in ps), "expected", round(0.10 * len(ps), 1), "| p > 0.90:", sum(v > 0.90 for v in ps),
      "| smallest p:", ps[:3], "| largest p:", ps[-3:])
ks = max(max(abs((i + 1) / len(ps) - v), abs(i / len(ps) - v)) for i, v in enumerate(ps))
print("Kolmogorov-Smirnov distance from uniform:", round(ks, 3), "| 5% critical value approx:", round(1.358 / len(ps) ** 0.5, 3))
print("mean z:", round(sum(zs) / len(zs), 3), "| sd of z:", round((sum((z - sum(zs) / len(zs)) ** 2 for z in zs) / (len(zs) - 1)) ** 0.5, 3))

plt.rcParams.update({"font.size": 8, "font.family": "DejaVu Sans"})
# Figure 1: forest plot
fig, ax = plt.subplots(figsize=(7.2, 11.6))
colors = {}
palette = ["#1b6ca8", "#b8860b", "#2e8b57", "#8b3a62", "#c0504d", "#4b4b8f", "#555555"]
y = len(rows)
ticks, labels = [], []
for r in rows:
    if r["system"] not in colors:
        colors[r["system"]] = palette[len(colors)]
    c = colors[r["system"]]
    ax.plot([r["ci95_low"] * 100, r["ci95_high"] * 100], [y, y], color=c, lw=1.2)
    ax.plot(r["difference"] * 100, y, "o", color=c, ms=3.5)
    ticks.append(y)
    labels.append(r["test"])
    y -= 1
ax.axvline(0, color="black", lw=0.6)
ax.set_yticks(ticks)
ax.set_yticklabels(labels, fontsize=6)
ax.set_ylim(0, len(rows) + 1)
ax.set_xlabel("Observed minus expected share, percentage points (95% interval)")
ax.legend([plt.Line2D([0], [0], color=c, lw=2) for c in colors.values()], list(colors), fontsize=6, loc="lower right", frameon=False)
fig.tight_layout()
fig.savefig(os.path.join(HERE, "fig1_forest.png"), dpi=300, bbox_inches="tight")
fig.savefig(os.path.join(HERE, "fig1_forest.pdf"), bbox_inches="tight")
plt.close(fig)

# Figure 2: Gauquelin series against independent data
ind = [r for r in rows if r["system"] == "Gauquelin, independent"]
fig, ax = plt.subplots(figsize=(6.5, 3.2))
y = 0
ticks, labels = [], []
for label, n, o, e, sd in GAUQUELIN:
    ax.errorbar((o - e) * 100, y, xerr=1.96 * sd * 100, fmt="s", color="#c0504d", ms=4, lw=1.2)
    ticks.append(y); labels.append(f"Gauquelin: {label}, n = {n:,}"); y -= 1
y -= 0.5
for r in ind:
    ax.errorbar(r["difference"] * 100, y, xerr=1.96 * r["sd"] * 100, fmt="o", color="#1b6ca8", ms=4, lw=1.2)
    ticks.append(y); labels.append(f"Independent: {r['test'].replace(' in key sectors', '')}, n = {r['n']:,}"); y -= 1
ax.axvline(0, color="black", lw=0.6)
ax.set_yticks(ticks)
ax.set_yticklabels(labels, fontsize=6.5)
ax.set_xlabel("Observed minus expected share in key sectors,\npercentage points (95% interval)")
fig.tight_layout()
fig.savefig(os.path.join(HERE, "fig2_gauquelin.png"), dpi=300, bbox_inches="tight")
fig.savefig(os.path.join(HERE, "fig2_gauquelin.pdf"), bbox_inches="tight")
plt.close(fig)

# Figure 3: z-scores of the natal scan against the standard normal
scan = json.load(open(os.path.join(ROOT, "experiments/2026-12-18_natal_scan/train_all.json"), encoding="utf-8"))
z = [x["z"] for x in scan if x["z"] is not None and not math.isnan(x["z"])]
fig, ax = plt.subplots(figsize=(5.0, 3.2))
ax.hist(z, bins=[-6 + 0.25 * k for k in range(49)], density=True, color="#9db8d2", edgecolor="white", lw=0.3, label=f"{len(z):,} group-by-feature tests")
xs = [-6 + 0.02 * k for k in range(601)]
ax.plot(xs, [math.exp(-x * x / 2) / math.sqrt(2 * math.pi) for x in xs], color="black", lw=0.9, label="Standard normal")
ax.set_xlabel("z-score (training part)")
ax.set_ylabel("Density")
ax.legend(frameon=False, fontsize=7)
fig.tight_layout()
fig.savefig(os.path.join(HERE, "fig3_scan_z.png"), dpi=300, bbox_inches="tight")
fig.savefig(os.path.join(HERE, "fig3_scan_z.pdf"), bbox_inches="tight")
plt.close(fig)
print("scan z: n", len(z), "mean", round(sum(z) / len(z), 3), "sd", round((sum(v * v for v in z) / len(z) - (sum(z) / len(z)) ** 2) ** 0.5, 3))
