"""Experiment 13: Gauquelin sectors. Definitions and procedure: PREREG.md."""
import collections
import csv
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sectors  # noqa: E402
from sectors import natal  # noqa: E402

PERMUTATIONS = 10_000
ROOT = natal.ROOT
rng = np.random.default_rng(20261218)
tab = sectors.Table()


def test(planet, jd, lat, lon, day):
    """Observed shares (key, extended) and permutations of dates within 20-year intervals."""
    s = tab.sector(planet, jd, lat, lon)
    obs = np.array([sectors.key_share(s), sectors.wide_share(s)])
    bins = day // (365.25 * 20)
    order = [np.flatnonzero(bins == b) for b in np.unique(bins)]
    null = np.zeros((PERMUTATIONS, 2))
    for start in range(0, PERMUTATIONS, 100):
        donor = np.tile(day, (100, 1))
        for idx in order:
            for r in range(100):
                donor[r, idx] = day[rng.permutation(idx)]
        sp = tab.sector(planet, jd + (donor - day), lat, lon)
        null[start:start + 100] = np.stack([sectors.key_share(sp), sectors.wide_share(sp)], axis=1)
    p = (1 + (null >= obs).sum(axis=0)) / (1 + PERMUTATIONS)
    return s, obs, null.mean(axis=0), null.std(axis=0), p


def line(name, planet, n, obs, exp, sd, p, k=0):
    print(f"{name} | {planet} | {n} | {obs[k]:.4f} | {exp[k]:.4f} | {obs[k] - exp[k]:+.4f} | {sd[k]:.4f} | {p[k]:.4f}", flush=True)


keys, jd, lat, lon, day, hold, cats = natal.load()
pairs = {"adb:" + r["ADB_ID"] for r in csv.DictReader(
    open(os.path.join(ROOT, "data/interim/adb_ogdb.csv"), encoding="utf-8"), delimiter=";")}
indep = np.array([("gauquelin" not in c.lower()) and (k not in pairs) for k, c in zip(keys, natal.COLLECTOR)])
print(f"людей {len(keys)}; независимых {int(indep.sum())}")

TESTS = [("G1", "Марс", "Vocation : Sports"), ("G2", "Марс", "Vocation : Military"),
         ("G3", "Юпитер", "Vocation : Entertainment : Actor/ Actress"), ("G4", "Юпитер", "Vocation : Politics"),
         ("G5", "Сатурн", "Vocation : Science"), ("G6", "Луна", "Vocation : Writers")]
HEAD = "проверка | светило | людей | наблюдаемая доля | при перестановках | разность | ст. отклонение | p"
results, mars_sports = [], None
print("\n1. Независимая выборка, ключевые секторы\n" + HEAD)
for code, planet, group in TESTS:
    m = cats[group][indep[cats[group]]]
    s, obs, exp, sd, p = test(planet, jd[m], lat[m], lon[m], day[m])
    results.append((code, planet, len(m), obs, exp, sd, p))
    line(f"{code} {group}", planet, len(m), obs, exp, sd, p)
    if code == "G1":
        mars_sports = s
print("\n2. Независимая выборка, расширенные секторы\n" + HEAD)
for code, planet, n, obs, exp, sd, p in results:
    line(code, planet, n, obs, exp, sd, p, k=1)

print("\n3. Выдающиеся спортсмены независимой выборки (Top 5% of Profession)\n" + HEAD)
m = np.intersect1d(cats["Vocation : Sports"], cats["Notable : Famous : Top 5% of Profession"])
m = m[indep[m]]
_, obs, exp, sd, p = test("Марс", jd[m], lat[m], lon[m], day[m])
line("ключевые", "Марс", len(m), obs, exp, sd, p)
line("расширенные", "Марс", len(m), obs, exp, sd, p, k=1)

print("\n4. Исходные данные Гоклена по сериям, ключевые секторы\n" + HEAD)
series = {r["OGID"]: r["GQID"].split("-")[0] for r in csv.DictReader(
    open(os.path.join(ROOT, "data/raw/ogdb/ogdb-time.csv"), encoding="utf-8"), delimiter=";") if r["GQID"]}
og = collections.defaultdict(list)
for row in open(os.path.join(ROOT, "data/interim/charts.jsonl"), encoding="utf-8"):
    c = json.loads(row)
    if c["ogid"] in series and abs(c["lat"]) < 60 and natal.JD0 + 400 < c["jd_ut"] < natal.JD1 - 400:
        og[series[c["ogid"]]].append((c["jd_ut"], c["lat"], c["lon"]))
for ser, planet, what in (("A1", "Марс", "спортсмены"), ("A3", "Марс", "военные"), ("A5", "Юпитер", "актёры и политики"),
                          ("A2", "Сатурн", "учёные и врачи"), ("A6", "Луна", "писатели")):
    a = np.array(og[ser])
    _, obs, exp, sd, p = test(planet, a[:, 0], a[:, 1], a[:, 2], np.floor(a[:, 0] + 0.5))
    line(f"серия {ser}, {what}", planet, len(a), obs, exp, sd, p)

print("\n5. Марс у спортсменов независимой выборки по 12 секторам (доля)")
twelve = (np.floor(mars_sports).astype(int) - 1) // 3 + 1
print(" | ".join(f"{k}: {(twelve == k).mean():.4f}" for k in range(1, 13)))
