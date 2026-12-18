"""Experiment 15: Four Pillars (BaZi), the annual pillar and events. Definitions and procedure: PREREG.md."""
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
SEED = 20261218

d = engine.Data("adb-all")
day_stem, day_branch = bazi.day_pillar(d.jd, d.geo_lon)
dm = day_stem // 2
spouse = np.where(d.sex == "M", bazi.controls(dm), (dm + 3) % 5)   # wealth for men, power for women
print(f"людей с картами: {len(d.qids)}; столпы дня по стволам: {np.bincount(day_stem, minlength=10).tolist()}")


def marriage(chart, age):
    ys, yb = bazi.year_pillar(d.jd[chart] + age)
    star = (ys // 2 == spouse[chart]) | (bazi.BRANCH_ELEMENT[yb] == spouse[chart])
    return np.array([star.mean(), (yb == bazi.six_harmony(day_branch[chart])).mean(),
                     (yb == bazi.clash(day_branch[chart])).mean()])


def branch_clash(chart, age):
    _, yb = bazi.year_pillar(d.jd[chart] + age)
    return np.array([(yb == bazi.clash(day_branch[chart])).mean()])


def double_clash(chart, age):
    ys, yb = bazi.year_pillar(d.jd[chart] + age)
    return np.array([((ys == (day_stem[chart] + 6) % 10) & (yb == bazi.clash(day_branch[chart]))).mean()])


print("проверка | людей | событий | наблюдаемая доля | при перестановках | разность | ст. отклонение | p")
for etype, stat, names in (("marriage", marriage, ["Z1 брак: звезда супруга в годе", "Z2 брак: слияние с ветвью дня",
                                                     "Z3 брак: противостояние ветви дня"]),
                           ("life_hardship", branch_clash, ["Z4 тяжёлые события: противостояние ветви дня"]),
                           ("death", branch_clash, ["Z5 смерть: противостояние ветви дня"]),
                           ("hardship", double_clash, ["Z6 беды и смерть: небо подавляет, земля противостоит"])):
    people, events, obs, null = engine.permutation_test(d, etype, stat, PERMUTATIONS, SEED)
    for k, name in enumerate(names):
        p = (1 + (null[:, k] >= obs[k]).sum()) / (1 + PERMUTATIONS)
        print(f"{name} | {people} | {events} | {obs[k]:.4f} | {null[:, k].mean():.4f} | "
              f"{obs[k] - null[:, k].mean():+.4f} | {null[:, k].std():.4f} | {p:.4f}", flush=True)
