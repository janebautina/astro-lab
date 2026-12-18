"""Опыт 5: поиск закономерностей. Определения и порядок: PREREG.md в этой папке.

Запуск:  python experiments/2026-12-17_pattern_scan/run.py train
         python experiments/2026-12-17_pattern_scan/run.py holdout   (один раз; читает top5.json)
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import engine  # noqa: E402
from engine import MOON, SUN  # noqa: E402

SEED = 20261217
FAMILIES = ["AD управляет домом", "MD управляет домом", "AD стоит в доме", "MD стоит в доме",
            "Юпитер от лагны", "Сатурн от лагны", "Юпитер от Луны", "Сатурн от Луны",
            "Юпитер от Солнца", "Сатурн от Солнца", "Раху от лагны"]


def make_stat(d):
    def stat(chart, age):
        md, ad, jup, sat, rahu = d.primitives(chart, age)
        out = []
        for lord in (ad, md):                                   # семейства 1–2
            mask = d.rules_mask[chart, lord]
            out.append([((mask >> h) & 1).sum() for h in range(12)])
        for lord in (ad, md):                                   # семейства 3–4
            out.append(np.bincount(d.house[chart, lord], minlength=12))
        lagna, moon, sun = d.lagna[chart], d.sign[chart, MOON], d.sign[chart, SUN]
        for tr, ref in ((jup, lagna), (sat, lagna), (jup, moon), (sat, moon), (jup, sun), (sat, sun), (rahu, lagna)):
            out.append(np.bincount((tr - ref) % 12, minlength=12))
        return np.concatenate(out).astype(float)
    return stat


def label(k):
    return f"{FAMILIES[k // 12]} {k % 12 + 1}"


def train():
    d = engine.Data("train")
    rows = []
    for etype in engine.EVENT_TYPES:
        people, events, obs, null = engine.permutation_test(d, etype, make_stat(d), 2000, SEED)
        mean, sd = null.mean(axis=0), null.std(axis=0)
        z = (obs - mean) / sd
        for k in range(len(obs)):
            rows.append({"event": etype, "k": k, "feature": label(k), "people": people, "events": events,
                         "observed": obs[k] / events, "expected": mean[k] / events, "z": float(z[k])})
    rows.sort(key=lambda r: -abs(r["z"]))
    zs = np.array([r["z"] for r in rows])
    print(f"проверок: {len(rows)}; |z| > 2: {(abs(zs) > 2).sum()}; |z| > 3: {(abs(zs) > 3).sum()}; наибольшее |z|: {abs(zs).max():.2f}")
    print("событие | признак | событий | наблюдаемая доля | при перестановках | z")
    for r in rows[:10]:
        print(f"{r['event']} | {r['feature']} | {r['events']} | {r['observed']:.4f} | {r['expected']:.4f} | {r['z']:+.2f}")
    json.dump(rows[:5], open(os.path.join(HERE, "top5.json"), "w"), ensure_ascii=False, indent=1)
    json.dump(rows, open(os.path.join(HERE, "train_all.json"), "w"), ensure_ascii=False)


def holdout():
    top = json.load(open(os.path.join(HERE, "top5.json")))
    d = engine.Data("holdout")
    print("событие | признак | z на обучающей | событий | наблюдаемая доля | при перестановках | p")
    for r in top:
        people, events, obs, null = engine.permutation_test(d, r["event"], make_stat(d), 5000, SEED)
        k = r["k"]
        tail = (null[:, k] >= obs[k]) if r["z"] > 0 else (null[:, k] <= obs[k])
        p = (1 + tail.sum()) / (1 + len(null))
        print(f"{r['event']} | {r['feature']} | {r['z']:+.2f} | {events} | {obs[k] / events:.4f} | {null[:, k].mean() / events:.4f} | {p:.4f}")


if __name__ == "__main__":
    train() if sys.argv[1] == "train" else holdout()
