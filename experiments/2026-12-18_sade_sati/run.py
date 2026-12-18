"""Experiment 14: Sade Sati. Definitions and procedure: PREREG.md."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import engine  # noqa: E402
from engine import MOON  # noqa: E402

PERMUTATIONS = 10_000
SEED = 20261218
SADE = np.isin(np.arange(12), [11, 0, 1])   # Saturn sign minus Moon sign: 12th, 1st, 2nd

d = engine.Data("adb-all")


def stat(chart, age):
    _, _, _, sat, _ = d.primitives(chart, age)
    rel = (sat - d.sign[chart, MOON]) % 12
    return np.array([SADE[rel].mean(), (rel == 0).mean()])


print(f"людей с картами: {len(d.qids)}; перестановок: {PERMUTATIONS}")
print("событие | людей | событий | сади-сати: доля | при перестановках | разность | ст. откл. | p (больше) | "
      "Сатурн в знаке Луны: доля | при перестановках | p (больше)")
for name, etype in (("SS1 тяжёлые события при жизни", "life_hardship"), ("SS2 собственная смерть", "death"),
                    ("смерть близкого", "kin_death"), ("здоровье", "health"), ("преступление", "crime"),
                    ("развод", "divorce"), ("брак", "marriage"), ("премия", "prize")):
    people, events, obs, null = engine.permutation_test(d, etype, stat, PERMUTATIONS, SEED)
    p = (1 + (null >= obs).sum(axis=0)) / (1 + PERMUTATIONS)
    m, sd = null.mean(axis=0), null.std(axis=0)
    print(f"{name} | {people} | {events} | {obs[0]:.4f} | {m[0]:.4f} | {obs[0] - m[0]:+.4f} | {sd[0]:.4f} | {p[0]:.4f} | "
          f"{obs[1]:.4f} | {m[1]:.4f} | {p[1]:.4f}", flush=True)
