"""Experiment 8: rules about death and marriage on Astro-Databank people. Definitions and procedure: PREREG.md.

Run:  python experiments/2026-12-18_adb_replication/run.py train
      python experiments/2026-12-18_adb_replication/run.py holdout D-MD M2   (once)
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import engine  # noqa: E402

PERMUTATIONS = 5000
SEED = 20261218
J_INFL = np.isin(np.arange(12), [0, 4, 6, 8])   # target sign minus Jupiter sign
S_INFL = np.isin(np.arange(12), [0, 2, 6, 9])   # target sign minus Saturn sign
TRINE = np.isin(np.arange(12), [0, 4, 8])
NAMES = {"death": ["D-AD", "D-MD", "D-BOTH"], "marriage": ["M1-MD", "M1-AD", "M2", "M3"]}


def house_mask(d, houses):
    """9-bit graha mask: rulers of the given houses and grahas placed in them."""
    mask = np.zeros(len(d.qids), dtype=np.int64)
    for h in houses:
        mask |= 1 << d.lord_of_house[:, h - 1]
        for g in range(9):
            mask |= (d.house[:, g] == h - 1).astype(np.int64) << g
    return mask


def make_stat(d, etype):
    maraka, seventh = house_mask(d, (2, 7)), house_mask(d, (7,))

    def stat(chart, age):
        md, ad, jup, sat, _ = d.primitives(chart, age)
        if etype == "death":
            a, m = (maraka[chart] >> ad) & 1, (maraka[chart] >> md) & 1
            v = [a, m, a & m]
        else:
            t1, t2 = (d.lagna[chart] + 6) % 12, d.lord_sign[chart, 6]
            double = (J_INFL[(t1 - jup) % 12] | J_INFL[(t2 - jup) % 12]) & (S_INFL[(t1 - sat) % 12] | S_INFL[(t2 - sat) % 12])
            v = [(seventh[chart] >> md) & 1, (seventh[chart] >> ad) & 1, double, TRINE[(jup - t2) % 12]]
        return np.array([x.mean() for x in v])
    return stat


def main():
    part, chosen = sys.argv[1], set(sys.argv[2:])
    if part == "holdout" and len(chosen) != 2:
        sys.exit("На отложенной части проверяются два выбранных варианта, по одному на сферу.")
    d = engine.Data("adb-" + part)
    print(f"часть: {part}; людей с картами: {len(d.qids)}; перестановок: {PERMUTATIONS}")
    print("вариант | людей | событий | наблюдаемая доля | при перестановках | разность | ст. отклонение | p")
    for etype, names in NAMES.items():
        people, events, obs, null = engine.permutation_test(d, etype, make_stat(d, etype), PERMUTATIONS, SEED)
        for k, name in enumerate(names):
            if chosen and name not in chosen:
                continue
            p = (1 + (null[:, k] >= obs[k]).sum()) / (1 + PERMUTATIONS)
            print(f"{name} | {people} | {events} | {obs[k]:.4f} | {null[:, k].mean():.4f} | "
                  f"{obs[k] - null[:, k].mean():+.4f} | {null[:, k].std():.4f} | {p:.4f}")


if __name__ == "__main__":
    main()
