"""Experiment 18: the nine palaces method. Definitions and procedure: PREREG.md."""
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
birth_year = bazi.lichun_year(d.jd)
print(f"людей: {len(d.qids)}; звёзды года рождения 1..9: {np.bincount(bazi.nine_star(birth_year), minlength=10)[1:].tolist()}")


def make(hit):
    mask = np.isin(np.arange(10), hit)

    def stat(chart, age):
        palace = bazi.nine_palace(birth_year[chart], bazi.lichun_year(d.jd[chart] + age))
        return np.concatenate([[mask[palace].mean()], np.bincount(palace, minlength=10)[1:] / len(palace)])
    return stat


print("проверка | людей | событий | наблюдаемая доля | при перестановках | разность | ст. отклонение | p")
tables = []
for name, etype, hit in (("K1 брак: дворец 4 или 7", "marriage", (4, 7)), ("K2 смерть: дворец 1 или 5", "death", (1, 5)),
                         ("K3 тяжёлые события: дворец 1 или 5", "life_hardship", (1, 5)),
                         ("K4 работа и положение: дворец 3 или 6", "job", (3, 6)), ("K5 премия: дворец 9", "prize", (9,))):
    people, events, obs, null = engine.permutation_test(d, etype, make(hit), PERMUTATIONS, SEED)
    p = (1 + (null[:, 0] >= obs[0]).sum()) / (1 + PERMUTATIONS)
    print(f"{name} | {people} | {events} | {obs[0]:.4f} | {null[:, 0].mean():.4f} | {obs[0] - null[:, 0].mean():+.4f} | "
          f"{null[:, 0].std():.4f} | {p:.4f}", flush=True)
    tables.append((name.split(":")[0], obs[1:], null[:, 1:].mean(axis=0)))
print("\nДоли по дворцам 1..9: наблюдаемые / при перестановках")
for name, o, e in tables:
    print(name, "|", " ".join(f"{a:.4f}/{b:.4f}" for a, b in zip(o, e)))
