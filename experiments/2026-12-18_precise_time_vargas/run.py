"""Experiment 9: divisional charts on records with a precise time. Definitions and procedure: PREREG.md."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import engine  # noqa: E402
from engine import LORD_OF_SIGN  # noqa: E402

PERMUTATIONS = 10_000
SEED = 20261218

d = engine.Data("adb-precise")
d9 = (d.lagna_lon // (30 / 9)).astype(int) % 12
masks = {
    "marriage": ("N", (1 << LORD_OF_SIGN[d9]) | (1 << LORD_OF_SIGN[(d9 + 6) % 12])),
    "child": ("S", (1 << LORD_OF_SIGN[d.d7_lagna]) | (1 << LORD_OF_SIGN[(d.d7_lagna + 4) % 12])),
    "job": ("T", 1 << LORD_OF_SIGN[(d.d10_lagna + 9) % 12]),
}
print(f"людей с картами: {len(d.qids)}; перестановок: {PERMUTATIONS}")
print("вариант | людей | событий | наблюдаемая доля | при перестановках | разность | ст. отклонение | p")
for etype, (code, mask) in masks.items():
    def stat(chart, age, mask=mask):
        md, ad, *_ = d.primitives(chart, age)
        return np.array([((mask[chart] >> md) & 1).mean(), ((mask[chart] >> ad) & 1).mean()])
    people, events, obs, null = engine.permutation_test(d, etype, stat, PERMUTATIONS, SEED)
    for k, level in enumerate(("MD", "AD")):
        p = (1 + (null[:, k] >= obs[k]).sum()) / (1 + PERMUTATIONS)
        print(f"{code}-{level} | {people} | {events} | {obs[k]:.4f} | {null[:, k].mean():.4f} | "
              f"{obs[k] - null[:, k].mean():+.4f} | {null[:, k].std():.4f} | {p:.4f}")
