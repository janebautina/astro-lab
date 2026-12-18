"""Опыт 20: положительный контроль, месяц рождения у спортсменов. Определения: PREREG.md."""
import datetime
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "2026-12-18_natal_scan"))
import natal  # noqa: E402

PERMUTATIONS = 10_000
rng = np.random.default_rng(20261218)
keys, _, _, _, day, _, cats = natal.load()
dates = [datetime.date.fromordinal(int(x)) for x in day]
year = np.array([x.year for x in dates])
month = np.array([x.month for x in dates])
sport = np.zeros(len(keys), dtype=bool)
sport[cats["Vocation : Sports"]] = True
print(f"людей: {len(keys)}; вне спорта: {int((~sport).sum())}")


def test(name, group, months, since=None, before=None):
    member = np.zeros(len(keys), dtype=bool)
    member[cats[group]] = True
    period = np.ones(len(keys), dtype=bool)
    if since:
        period &= year >= since
    if before:
        period &= year < before
    g = np.flatnonzero(member & period)
    ref = np.flatnonzero(~sport & period)
    hit = np.isin(month, months)
    obs = hit[g].mean()
    null = np.zeros(PERMUTATIONS)
    decade = year // 10
    pools = [(np.concatenate([g[decade[g] == x], ref[decade[ref] == x]]), int((decade[g] == x).sum())) for x in np.unique(decade[g])]
    for r in range(PERMUTATIONS):
        null[r] = sum(hit[rng.choice(pool, k, replace=False)].sum() for pool, k in pools) / len(g)
    p = (1 + (null >= obs).sum()) / (1 + PERMUTATIONS)
    print(f"{name} | {len(g)} | {obs:.4f} | {null.mean():.4f} | {obs - null.mean():+.4f} | {null.std():.4f} | {p:.4f}", flush=True)
    return g


print("проверка | людей | наблюдаемая доля | при перестановках | разность | ст. отклонение | p")
Q1 = (1, 2, 3)
g = test("C1 футболисты с 1960 года, январь-март", "Vocation : Sports : Soccer (Eur.Football)", Q1, since=1960)
test("C2 хоккеисты с 1960 года, январь-март", "Vocation : Sports : Hockey", Q1, since=1960)
test("описательно: футболисты до 1960 года, январь-март", "Vocation : Sports : Soccer (Eur.Football)", Q1, before=1960)
test("описательно: бейсболисты с 1960 года, август-октябрь", "Vocation : Sports : Baseball", (8, 9, 10), since=1960)
test("описательно: все спортсмены с 1960 года, январь-март", "Vocation : Sports", Q1, since=1960)
print("футболисты с 1960 года по кварталам:", " ".join(f"{((month[g] - 1) // 3 == q).mean():.4f}" for q in range(4)))
ref = np.flatnonzero(~sport & (year >= 1960))
print("вне спорта с 1960 года по кварталам:", " ".join(f"{((month[ref] - 1) // 3 == q).mean():.4f}" for q in range(4)))
