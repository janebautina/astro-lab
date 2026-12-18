"""Анализ чувствительности: внесение искусственной связи известной величины. См. README.md."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import engine  # noqa: E402
from engine import MOON  # noqa: E402

PERMUTATIONS = 2_000
SADE = np.isin(np.arange(12), [11, 0, 1])
d = engine.Data("adb-all")


def hit(chart, age):
    _, _, _, sat, _ = d.primitives(chart, age)
    return SADE[(sat - d.sign[chart, MOON]) % 12]


print("событие | внесено | событий | доля до | доля после | при перестановках | разность | ст. отклонение | z | p")
for etype, name, adds in (("death", "смерть", (0.0, 0.005, 0.010, 0.020)), ("marriage", "брак", (0.0, 0.010, 0.020, 0.030))):
    people, owner, age0 = d.events(etype)
    pos = np.searchsorted(people, owner)
    base = hit(owner, age0)
    for add in adds:
        rng = np.random.default_rng(20261218)
        age = age0.copy()
        miss = np.flatnonzero(~base)
        chosen = rng.choice(miss, int(round(add * len(age))), replace=False)
        todo = np.ones(len(chosen), dtype=bool)
        for step in range(1, 67):
            for sign in (1, -1):
                idx = chosen[todo]
                if not len(idx):
                    break
                cand = age0[idx] + sign * step * 30.0
                ok = (cand > 1) & (cand < d.max_age_days - 1)
                ok[ok] = hit(owner[idx][ok], cand[ok])
                age[idx[ok]] = cand[ok]
                todo[np.flatnonzero(todo)[ok]] = False
        obs = hit(owner, age).mean()
        null = np.array([hit(people[rng.permutation(len(people))][pos], age).mean() for _ in range(PERMUTATIONS)])
        p = (1 + (null >= obs).sum()) / (1 + PERMUTATIONS)
        print(f"{name} | {add:.3f} | {len(age)} | {base.mean():.4f} | {obs:.4f} | {null.mean():.4f} | {obs - null.mean():+.4f} | "
              f"{null.std():.4f} | {(obs - null.mean()) / null.std():+.2f} | {p:.4f}", flush=True)
