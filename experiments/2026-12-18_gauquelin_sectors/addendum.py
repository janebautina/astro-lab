"""Experiment 13, addendum after the result: only people born before 1950.

Gauquelin claimed that the association is visible only for natural births and disappears for those born
after the middle of the 20th century. This check was added after the main result became known.
"""
import csv
import datetime
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sectors  # noqa: E402
from sectors import natal  # noqa: E402

PERMUTATIONS = 10_000
rng = np.random.default_rng(20261219)
tab = sectors.Table()
keys, jd, lat, lon, day, hold, cats = natal.load()
pairs = {"adb:" + r["ADB_ID"] for r in csv.DictReader(
    open(os.path.join(natal.ROOT, "data/interim/adb_ogdb.csv"), encoding="utf-8"), delimiter=";")}
indep = np.array([("gauquelin" not in c.lower()) and (k not in pairs) for k, c in zip(keys, natal.COLLECTOR)])
old = day < datetime.date(1950, 1, 1).toordinal()
print("проверка | светило | людей | наблюдаемая доля | при перестановках | разность | ст. отклонение | p")
for code, planet, group in (("G1", "Марс", "Vocation : Sports"), ("G2", "Марс", "Vocation : Military"),
                            ("G3", "Юпитер", "Vocation : Entertainment : Actor/ Actress"), ("G4", "Юпитер", "Vocation : Politics"),
                            ("G5", "Сатурн", "Vocation : Science"), ("G6", "Луна", "Vocation : Writers")):
    m = cats[group]
    m = m[indep[m] & old[m]]
    j, la, lo, dd = jd[m], lat[m], lon[m], day[m]
    obs = sectors.key_share(tab.sector(planet, j, la, lo))
    bins = dd // (365.25 * 20)
    order = [np.flatnonzero(bins == b) for b in np.unique(bins)]
    null = np.zeros(PERMUTATIONS)
    for start in range(0, PERMUTATIONS, 100):
        donor = np.tile(dd, (100, 1))
        for idx in order:
            for r in range(100):
                donor[r, idx] = dd[rng.permutation(idx)]
        null[start:start + 100] = sectors.key_share(tab.sector(planet, j + (donor - dd), la, lo))
    p = (1 + (null >= obs).sum()) / (1 + PERMUTATIONS)
    print(f"{code} {group} | {planet} | {len(m)} | {obs:.4f} | {null.mean():.4f} | {obs - null.mean():+.4f} | {null.std():.4f} | {p:.4f}", flush=True)
