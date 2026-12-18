"""Experiment 10: periods of marriage for people with an unafflicted Venus. Definitions: PREREG.md."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import engine  # noqa: E402
from engine import GRAHAS, SUN, VENUS  # noqa: E402

PERMUTATIONS = 10_000
SEED = 20261218

d = engine.Data("adb-all")
sep = np.abs((d.lon[:, VENUS] - d.lon[:, SUN] + 180) % 360 - 180)
afflicted = (d.sign[:, VENUS] == 5) | (sep < np.where(d.venus_retro, 8, 10)) | np.isin(d.house[:, VENUS], [5, 7, 11])
people, owner, age = d.events("marriage")


def stat(chart, a):
    md, ad, *_ = d.primitives(chart, a)
    return np.concatenate([np.bincount(md, minlength=9), np.bincount(ad, minlength=9),
                           [((md == VENUS) | (ad == VENUS)).sum()]]) / len(a)


def run(mask):
    group = people[mask[people]]
    keep = mask[owner]
    own, a = owner[keep], age[keep]
    pos = np.searchsorted(group, own)
    obs = stat(own, a)
    rng = np.random.default_rng(SEED)
    null = np.array([stat(group[rng.permutation(len(group))][pos], a) for _ in range(PERMUTATIONS)])
    return len(group), len(a), obs, null


def venus_line(name, mask):
    n, ev, obs, null = run(mask)
    p = (1 + (null[:, 18] >= obs[18]).sum()) / (1 + PERMUTATIONS)
    print(f"{name} | {n} | {ev} | {obs[18]:.4f} | {null[:, 18].mean():.4f} | {obs[18] - null[:, 18].mean():+.4f} | {p:.4f}")
    return obs, null


print("1. Брак в махадашу или антардашу Венеры\nгруппа | людей | браков | наблюдаемая доля | при перестановках | разность | p")
obs, null = venus_line("нормальная Венера", ~afflicted)
venus_line("поражённая Венера", afflicted)
venus_line("нормальная Венера, мужчины", ~afflicted & (d.sex == "M"))
venus_line("нормальная Венера, женщины", ~afflicted & (d.sex == "F"))

print("\n2. Нормальная Венера: доля браков по периодам\nграха | махадаша: доля | при перестановках | z | антардаша: доля | при перестановках | z")
z = (obs - null.mean(axis=0)) / null.std(axis=0)
for g in range(9):
    print(f"{GRAHAS[g]} | {obs[g]:.4f} | {null[:, g].mean():.4f} | {z[g]:+.2f} | "
          f"{obs[9 + g]:.4f} | {null[:, 9 + g].mean():.4f} | {z[9 + g]:+.2f}")
