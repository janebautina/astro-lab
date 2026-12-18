"""Experiment 11: marriage in the mahadasha of the 7th house ruler. Definitions and procedure: PREREG.md."""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
import engine  # noqa: E402
import sample  # noqa: E402

PERMUTATIONS = 10_000
SEED = 20261218


def measure(d):
    mask = 1 << d.lord_of_house[:, 6]
    for g in range(9):
        mask |= (d.house[:, g] == 6).astype(np.int64) << g

    def stat(chart, age):
        md, *_ = d.primitives(chart, age)
        return np.array([((mask[chart] >> md) & 1).mean()])
    people, events, obs, null = engine.permutation_test(d, "marriage", stat, PERMUTATIONS, SEED)
    p = (1 + (null[:, 0] >= obs[0]).sum()) / (1 + PERMUTATIONS)
    return people, events, obs[0], null[:, 0].mean(), null[:, 0].std(), p


rows = []
print("выборка | людей | браков | наблюдаемая доля | при перестановках | разность | ст. отклонение | p")
for name, make in (("новая", lambda: sample.build()[0]), ("Гоклен, обучающая", lambda: engine.Data("train")),
                   ("Astro-Databank, обучающая", lambda: engine.Data("adb-train")),
                   ("Astro-Databank, отложенная", lambda: engine.Data("adb-holdout"))):
    people, events, obs, exp, sd, p = measure(make())
    rows.append((obs - exp, sd))
    print(f"{name} | {people} | {events} | {obs:.4f} | {exp:.4f} | {obs - exp:+.4f} | {sd:.4f} | {p:.4f}")
diff, sd = np.array(rows).T
w = 1 / sd ** 2
pooled, se = (w * diff).sum() / w.sum(), w.sum() ** -0.5
print(f"\nобщая разность {pooled:+.4f}; стандартная ошибка {se:.4f}; интервал от {pooled - 1.96 * se:+.4f} до {pooled + 1.96 * se:+.4f}; z {pooled / se:+.2f}")
