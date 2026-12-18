"""Robustness checks added after the reviewer's comments. See README.md."""
import csv
import datetime
import os
import sys

import numpy as np
import swisseph as swe

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
ROOT = os.path.dirname(EXP)
for p in (EXP, os.path.join(EXP, "2026-12-18_gauquelin_sectors"), os.path.join(ROOT, "astro")):
    sys.path.insert(0, p)
import bazi  # noqa: E402
import engine  # noqa: E402
import sectors  # noqa: E402
from engine import MOON  # noqa: E402
from sectors import natal  # noqa: E402

rng = np.random.default_rng(20261218)
keys, jd, lat, lon, day, hold, cats = natal.load()

# ---------- 1. The Gauquelin effect in Astro-Databank data ----------
tab = sectors.Table()
pairs = {"adb:" + r["ADB_ID"] for r in csv.DictReader(open(os.path.join(ROOT, "data/interim/adb_ogdb.csv"), encoding="utf-8"), delimiter=";")}
linked = np.array([("gauquelin" in c.lower()) or (k in pairs) for k, c in zip(keys, natal.COLLECTOR)])
print("1. Марс в ключевых секторах, спортсмены Astro-Databank\nгруппа | людей | наблюдаемая доля | при перестановках | разность | ст. отклонение | p")
for name, mask in (("связаны с Гокленом", linked), ("независимые", ~linked)):
    m = cats["Vocation : Sports"]
    m = m[mask[m]]
    j, a, b, dd = jd[m], lat[m], lon[m], day[m]
    obs = sectors.key_share(tab.sector("Марс", j, a, b))
    bins = dd // (365.25 * 20)
    order = [np.flatnonzero(bins == x) for x in np.unique(bins)]
    null = np.zeros(10_000)
    for start in range(0, 10_000, 100):
        donor = np.tile(dd, (100, 1))
        for idx in order:
            for r in range(100):
                donor[r, idx] = dd[rng.permutation(idx)]
        null[start:start + 100] = sectors.key_share(tab.sector("Марс", j + (donor - dd), a, b))
    p = (1 + (null >= obs).sum()) / (1 + len(null))
    print(f"{name} | {len(m)} | {obs:.4f} | {null.mean():.4f} | {obs - null.mean():+.4f} | {null.std():.4f} | {p:.4f}", flush=True)

# ---------- 2. Calibration of the numerology scan ----------
dates = [datetime.date.fromordinal(int(x)) for x in day]
year = np.array([x.year for x in dates])
dm = np.array([x.day + x.month for x in dates])
groups = [m for m in cats.values() if len(m) >= 300]


def scan(dm_values, permutations):
    z = []
    for m in groups:
        y, s = year[m], dm_values[m]
        null = np.array([np.bincount(1 + (rng.permutation(s) + y - 1) % 9, minlength=10)[1:] for _ in range(permutations)])
        obs = np.bincount(1 + (s + y - 1) % 9, minlength=10)[1:]
        z.extend((obs - null.mean(axis=0)) / null.std(axis=0))
    return np.array(z)


z = scan(dm, 1000)
print(f"\n2. Перебор нумерологии: сочетаний {len(z)}; среднее z {z.mean():+.3f}; разброс z {z.std():.3f}; "
      f"|z|>2: {int((np.abs(z) > 2).sum())}; |z|>3: {int((np.abs(z) > 3).sum())}")
decade = year // 10
counts2, counts3, sds = [], [], []
for _ in range(20):
    fake = dm.copy()
    for x in np.unique(decade):
        idx = np.flatnonzero(decade == x)
        fake[idx] = dm[rng.permutation(idx)]
    zz = scan(fake, 300)
    counts2.append(int((np.abs(zz) > 2).sum())); counts3.append(int((np.abs(zz) > 3).sum())); sds.append(zz.std())
print(f"20 искусственных наборов без связи: |z|>2 от {min(counts2)} до {max(counts2)}, в среднем {np.mean(counts2):.1f}; "
      f"|z|>3 от {min(counts3)} до {max(counts3)}, в среднем {np.mean(counts3):.1f}; разброс z в среднем {np.mean(sds):.3f}", flush=True)

# ---------- 3. Permutation within strata sex x 20 years ----------
d = engine.Data("adb-all")
by = bazi.lichun_year(d.jd)
stratum = np.where(d.sex == "M", 0, np.where(d.sex == "F", 1, 2)) * 1000 + by // 20
SADE = np.isin(np.arange(12), [11, 0, 1])
day_stem, day_branch = bazi.day_pillar(d.jd, d.geo_lon)
spouse = np.where(d.sex == "M", bazi.controls(day_stem // 2), (day_stem // 2 + 3) % 5)
F = swe.FLG_MOSEPH
T0 = swe.julday(1600, 1, 1, 0.0)
sat = np.array([swe.calc_ut(T0 + k, swe.SATURN, F)[0][0] for k in range(int(swe.julday(2140, 1, 1, 0.0) - T0))])
sun = np.array([swe.calc_ut(x, swe.SUN, F)[0][0] for x in d.jd])
moon = np.array([swe.calc_ut(x, swe.MOON, F)[0][0] for x in d.jd])


def sade(chart, age):
    return SADE[(d.primitives(chart, age)[3] - d.sign[chart, MOON]) % 12].mean()


def star(chart, age):
    ys, yb = bazi.year_pillar(d.jd[chart] + age)
    return ((ys // 2 == spouse[chart]) | (bazi.BRANCH_ELEMENT[yb] == spouse[chart])).mean()


def saturn(chart, age):
    t = sat[np.floor(d.jd[chart] + age - T0).astype(int)]
    hit = np.zeros(len(chart), dtype=bool)
    for pnt in (sun, moon):
        s = np.abs((t - pnt[chart] + 180) % 360 - 180)
        hit |= (s <= 5) | (np.abs(s - 90) <= 5) | (s >= 175)
    return hit.mean()


print("\n3. Перестановка внутри слоёв пол x 20-летний интервал\nпроверка | людей | событий | наблюдаемая доля | при перестановках | разность | ст. отклонение | p")
for name, etype, stat, known in (("SS1 тяжёлые события, сади-сати", "life_hardship", sade, False), ("SS2 смерть, сади-сати", "death", sade, False),
                                 ("Z1 брак, звезда супруга в годе", "marriage", star, True),
                                 ("W2 смерть, Сатурн к Солнцу или Луне", "death", saturn, False)):
    people, owner, age = d.events(etype)
    if known:
        keep = np.isin(d.sex[owner], ["M", "F"])
        owner, age = owner[keep], age[keep]
        people = np.unique(owner)
    pos = np.searchsorted(people, owner)
    st = stratum[people]
    blocks = [np.flatnonzero(st == x) for x in np.unique(st)]
    obs = stat(owner, age)
    null = np.zeros(5000)
    for r in range(5000):
        perm = np.arange(len(people))
        for g in blocks:
            perm[g] = g[rng.permutation(len(g))]
        null[r] = stat(people[perm][pos], age)
    p = (1 + (null >= obs).sum()) / (1 + len(null))
    print(f"{name} | {len(people)} | {len(age)} | {obs:.4f} | {null.mean():.4f} | {obs - null.mean():+.4f} | {null.std():.4f} | {p:.4f}", flush=True)
