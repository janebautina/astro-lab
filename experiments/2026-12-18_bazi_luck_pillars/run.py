"""Experiment 16: Four Pillars (BaZi), luck pillars and events. Definitions and procedure: PREREG.md."""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "astro"))
import bazi  # noqa: E402
import engine  # noqa: E402

PERMUTATIONS = 10_000
rng = np.random.default_rng(20261218)

d = engine.Data("adb-all")
n = len(d.qids)
day_stem, day_branch = bazi.day_pillar(d.jd, d.geo_lon)
year_stem, _ = bazi.year_pillar(d.jd)
male = d.sex == "M"
known = np.isin(d.sex, ["M", "F"])
dm = day_stem // 2
spouse = np.where(male, bazi.controls(dm), (dm + 3) % 5)
month = np.zeros(n, dtype=np.int64)
direction = np.zeros(n, dtype=np.int64)
start = np.zeros(n)
for i in range(n):
    month[i], direction[i], start[i] = bazi.month_and_luck(d.jd[i], int(year_stem[i]), bool(male[i]))
print(f"людей: {n}; с указанным полом: {int(known.sum())}; вперёд: {int((direction[known] == 1).sum())}; "
      f"средний возраст начала первого столпа, лет: {start[known].mean() / 365.25:.2f}")


def luck(chart, age):
    """Stem and branch of the luck pillar in effect at the given age."""
    k = np.where(age >= start[chart], np.floor((age - start[chart]) / 3652.5).astype(np.int64) + 1, 0)
    idx = (month[chart] + direction[chart] * k) % 60
    return idx % 10, idx % 12


def marriage(chart, age):
    ls, lb = luck(chart, age)
    star = (ls // 2 == spouse[chart]) | (bazi.BRANCH_ELEMENT[lb] == spouse[chart])
    return np.array([star.mean(), (lb == bazi.six_harmony(day_branch[chart])).mean(),
                     (lb == bazi.clash(day_branch[chart])).mean()])


def branch_clash(chart, age):
    _, lb = luck(chart, age)
    return np.array([(lb == bazi.clash(day_branch[chart])).mean()])


def double_clash(chart, age):
    ls, lb = luck(chart, age)
    return np.array([((ls == (day_stem[chart] + 6) % 10) & (lb == bazi.clash(day_branch[chart]))).mean()])


print("проверка | людей | событий | наблюдаемая доля | при перестановках | разность | ст. отклонение | p")
for etype, stat, names in (("marriage", marriage, ["L1 брак: звезда супруга в столпе удачи", "L2 брак: слияние с ветвью дня",
                                                     "L3 брак: противостояние ветви дня"]),
                           ("life_hardship", branch_clash, ["L4 тяжёлые события: противостояние ветви дня"]),
                           ("death", branch_clash, ["L5 смерть: противостояние ветви дня"]),
                           ("hardship", double_clash, ["L6 беды и смерть: небо подавляет, земля противостоит"])):
    people, owner, age = d.events(etype)
    keep = known[owner]
    owner, age = owner[keep], age[keep]
    people = np.unique(owner)
    pos = np.searchsorted(people, owner)
    groups = [np.flatnonzero(male[people]), np.flatnonzero(~male[people])]
    obs = stat(owner, age)
    null = np.zeros((PERMUTATIONS, len(obs)))
    for r in range(PERMUTATIONS):
        perm = np.arange(len(people))
        for g in groups:
            perm[g] = g[rng.permutation(len(g))]
        null[r] = stat(people[perm][pos], age)
    for k, name in enumerate(names):
        p = (1 + (null[:, k] >= obs[k]).sum()) / (1 + PERMUTATIONS)
        print(f"{name} | {len(people)} | {len(age)} | {obs[k]:.4f} | {null[:, k].mean():.4f} | "
              f"{obs[k] - null[:, k].mean():+.4f} | {null[:, k].std():.4f} | {p:.4f}", flush=True)
