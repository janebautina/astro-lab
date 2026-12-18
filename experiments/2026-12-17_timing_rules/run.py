"""Experiments 2–4: nine rules of the tradition. Definitions and procedure: PREREG.md in this folder.

Run:  python experiments/2026-12-17_timing_rules/run.py train
      python experiments/2026-12-17_timing_rules/run.py holdout C2 M1-AD B3-MD   (once)
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import engine  # noqa: E402
from engine import JUPITER, LORD_OF_SIGN  # noqa: E402

PERMUTATIONS = 5000
SEED = 20261217
J_INFL = np.isin(np.arange(12), [0, 4, 6, 8])   # target sign minus Jupiter sign
S_INFL = np.isin(np.arange(12), [0, 2, 6, 9])   # target sign minus Saturn sign
TRINE = np.isin(np.arange(12), [0, 4, 8])
SPHERES = {"C": "appointment", "M": "marriage", "B": "child_birth"}


def lord_masks(d):
    """9-bit graha masks for the rules about periods."""
    n = len(d.qids)
    def house_set(h, extra=()):
        m = 1 << d.lord_of_house[:, h - 1]
        for g in range(9):
            m |= (d.house[:, g] == h - 1).astype(np.int64) << g
        for g in extra:
            m |= 1 << g
        return m
    c3 = 1 << LORD_OF_SIGN[(d.d10_lagna + 9) % 12]
    b3 = (1 << LORD_OF_SIGN[d.d7_lagna]) | (1 << LORD_OF_SIGN[(d.d7_lagna + 4) % 12])
    assert len(c3) == n
    return {"C1": house_set(10), "C3": c3, "M1": house_set(7), "B1": house_set(5, extra=(JUPITER,)), "B3": b3}


def double_transit(d, chart, jup, sat, h):
    t1 = (d.lagna[chart] + h - 1) % 12
    t2 = d.lord_sign[chart, h - 1]
    j = J_INFL[(t1 - jup) % 12] | J_INFL[(t2 - jup) % 12]
    s = S_INFL[(t1 - sat) % 12] | S_INFL[(t2 - sat) % 12]
    return j & s


def make_stat(d, sphere, masks):
    def stat(chart, age):
        md, ad, jup, sat, _ = d.primitives(chart, age)
        hit = lambda key, lord: (masks[key][chart] >> lord) & 1  # noqa: E731
        if sphere == "C":
            v = [hit("C1", md), hit("C1", ad), double_transit(d, chart, jup, sat, 10), hit("C3", md), hit("C3", ad)]
        elif sphere == "M":
            v = [hit("M1", md), hit("M1", ad), double_transit(d, chart, jup, sat, 7),
                 TRINE[(jup - d.lord_sign[chart, 6]) % 12]]
        else:
            v = [hit("B1", md), hit("B1", ad), double_transit(d, chart, jup, sat, 5), hit("B3", md), hit("B3", ad)]
        return np.array([x.mean() for x in v])
    return stat


NAMES = {"C": ["C1-MD", "C1-AD", "C2", "C3-MD", "C3-AD"], "M": ["M1-MD", "M1-AD", "M2", "M3"],
         "B": ["B1-MD", "B1-AD", "B2", "B3-MD", "B3-AD"]}


def main():
    part = sys.argv[1]
    chosen = set(sys.argv[2:])
    if part == "holdout" and len(chosen) != 3:
        sys.exit("На отложенной части проверяются три выбранных варианта, по одному на сферу.")
    d = engine.Data(part)
    masks = lord_masks(d)
    print(f"часть: {part}; перестановок: {PERMUTATIONS}")
    print("вариант | людей | событий | наблюдаемая доля | средняя при перестановках | разность | p")
    for sphere, etype in SPHERES.items():
        people, events, obs, null = engine.permutation_test(d, etype, make_stat(d, sphere, masks), PERMUTATIONS, SEED)
        for k, name in enumerate(NAMES[sphere]):
            if chosen and name not in chosen:
                continue
            p = (1 + (null[:, k] >= obs[k]).sum()) / (1 + PERMUTATIONS)
            print(f"{name} | {people} | {events} | {obs[k]:.4f} | {null[:, k].mean():.4f} | {obs[k] - null[:, k].mean():+.4f} | {p:.4f}")


if __name__ == "__main__":
    main()
