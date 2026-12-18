"""Experiment 12: scan of "group x chart feature". Definitions and procedure: PREREG.md.

Run:  python experiments/2026-12-18_natal_scan/run.py train     (writes train_all.json and top20.json)
      python experiments/2026-12-18_natal_scan/run.py holdout   (once)
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import natal  # noqa: E402

SEED = 20261218


def main():
    part = sys.argv[1]
    sky = natal.Sky()
    keys, jd, lat, lon, day, hold, cats = natal.load()
    train = ~hold
    groups = sorted(k for k, v in cats.items() if train[v].sum() >= natal.MIN_GROUP)
    rng = np.random.default_rng(SEED)
    if part == "train":
        rows = []
        for n, name in enumerate(groups):
            members = cats[name][train[cats[name]]]
            obs, null = natal.scan_group(sky, members, jd, lat, lon, day, 500, rng)
            mean, sd = null.mean(axis=0), null.std(axis=0)
            for k in range(120):
                rows.append({"group": name, "k": k, "feature": natal.label(k), "people": len(members),
                             "observed": int(obs[k]), "expected": float(mean[k]),
                             "z": float((obs[k] - mean[k]) / sd[k]) if sd[k] > 0 else 0.0})
            print(n + 1, len(groups), name, flush=True)
        rows.sort(key=lambda r: -abs(r["z"]))
        z = np.abs([r["z"] for r in rows])
        print(f"проверок {len(rows)}; |z| > 2: {(z > 2).sum()}; |z| > 3: {(z > 3).sum()}; |z| > 4: {(z > 4).sum()}; наибольшее {z.max():.2f}")
        for r in rows[:20]:
            print(f"{r['group']} | {r['feature']} | {r['people']} | {r['observed']} | {r['expected']:.1f} | {r['z']:+.2f}")
        json.dump(rows, open(os.path.join(HERE, "train_all.json"), "w"), ensure_ascii=False)
        json.dump(rows[:20], open(os.path.join(HERE, "top20.json"), "w"), ensure_ascii=False, indent=1)
    else:
        top = json.load(open(os.path.join(HERE, "top20.json")))
        print("группа | признак | z на обучающей | людей | наблюдается | ожидается | p")
        cache = {}
        for r in top:
            if r["group"] not in cache:
                members = cats[r["group"]][hold[cats[r["group"]]]]
                cache[r["group"]] = (len(members),) + natal.scan_group(sky, members, jd, lat, lon, day, 5000, rng)
            n, obs, null = cache[r["group"]]
            k = r["k"]
            tail = (null[:, k] >= obs[k]) if r["z"] > 0 else (null[:, k] <= obs[k])
            p = (1 + tail.sum()) / (1 + len(null))
            print(f"{r['group']} | {r['feature']} | {r['z']:+.2f} | {n} | {int(obs[k])} | {null[:, k].mean():.1f} | {p:.4f}", flush=True)


if __name__ == "__main__":
    main()
