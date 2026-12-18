"""Experiment 7: accuracy of the birth time. Definitions: PREREG.md in this folder."""
import collections
import csv
import json
import os
import re
import sys

import numpy as np
import swisseph as swe

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import engine  # noqa: E402
from engine import DASHA, MOON, NAK, ROOT, varga_sign  # noqa: E402

FLAGS = swe.FLG_MOSEPH | swe.FLG_SIDEREAL
SHIFTS = [-60, -30, -15, -5, 5, 15, 30, 60]
NAMES = ["знак лагны", "лагна D10", "лагна D7", "знак Луны", "управитель MD", "управитель AD"]


def features(jd, lat, lon):
    """Lagna sign, D10 lagna, D7 lagna, Moon sign, Moon longitude."""
    asc = swe.houses_ex(jd, lat, lon, b"W", swe.FLG_SIDEREAL)[1][0]
    moon = swe.calc_ut(jd, swe.MOON, FLAGS)[0][0]
    return int(asc // 30), varga_sign(asc, 10, 8), varga_sign(asc, 7, 6), int(moon // 30), moon


def dasha_lords(moon, jd_birth, jd_events):
    """Mahadasha and antardasha rulers on the event dates."""
    first = int(moon // NAK) % 9
    t = jd_birth - DASHA[first][1] * 365.25 * ((moon % NAK) / NAK)
    ends, lords = [], []
    for m in range(14):
        md, years = DASHA[(first + m) % 9]
        for s in range(9):
            ad, sub = DASHA[(first + m + s) % 9]
            t += years * sub / 120 * 365.25
            ends.append(t)
            lords.append((md, ad))
    return [lords[k] for k in np.searchsorted(ends, jd_events, side="right")]


def main():
    ogdb = {r["OGID"]: r for r in csv.DictReader(
        open(os.path.join(ROOT, "data/raw/ogdb/ogdb-time.csv"), encoding="utf-8"), delimiter=";")}
    people = []
    for part in ("train", "holdout"):
        d = engine.Data(part)
        _, owner, age = d.events("appointment")
        ev = collections.defaultdict(list)
        for i, a in zip(owner, age):
            ev[d.qids[i]].append(d.jd[i] + a)
        geo = {}
        for line in open(os.path.join(ROOT, "data/interim/charts.jsonl"), encoding="utf-8"):
            c = json.loads(line)
            geo[c["ogid"]] = (c["jd_ut"], c["lat"], c["lon"], c["lagna"]["sign"])
        for ogid, qid in d.ogid_qid:
            people.append((ogid, *geo[ogid], np.array(ev.get(qid, []))))
    print(f"людей: {len(people)}")

    # A. minutes
    kinds = collections.defaultdict(collections.Counter)
    half = {}
    for ogid, *_ in people:
        r = ogdb[ogid]
        m = re.match(r"(\d{4})-\d\d-\d\d \d\d:(\d\d)", r["DATE"]) or re.match(r"(\d{4})-\d\d-\d\d \d\d:(\d\d)", r["DATE-UT"])
        local = bool(re.match(r"\d{4}-\d\d-\d\d \d\d:\d\d", r["DATE"]))
        minute = int(m.group(2))
        kind = ":00" if minute == 0 else ":30" if minute == 30 else ":15, :45" if minute in (15, 45) else \
            "кратно 5" if minute % 5 == 0 else "прочие"
        century = f"{m.group(1)[:2]}00-е" if local else "только UT"
        kinds[century][kind] += 1
        if local:
            kinds["все с гражданским временем"][kind] += 1
        half[ogid] = (30 if kind == ":00" else 15 if kind in (":30", ":15, :45") else 2.5) if local else None
    order = [":00", ":30", ":15, :45", "кратно 5", "прочие"]
    print("\nA. минуты записи\nгруппа | записей | " + " | ".join(order))
    for g in sorted(kinds):
        n = sum(kinds[g].values())
        if n:
            print(f"{g} | {n} | " + " | ".join(f"{kinds[g][k] / n:.4f}" for k in order))

    # B and C
    rng = np.random.default_rng(20261217)
    changed = {s: np.zeros(6) for s in SHIFTS}
    model = np.zeros(6)
    n_model = n_model_ev = n_ev = mismatch = 0
    for ogid, jd, lat, lon, stored_sign, events in people:
        base = features(jd, lat, lon)
        mismatch += base[0] != stored_sign
        base_lords = dasha_lords(base[4], jd, events) if len(events) else []
        n_ev += len(events)

        def diff(minutes):
            f = features(jd + minutes / 1440, lat, lon)
            out = np.array([f[k] != base[k] for k in range(4)] + [0, 0], dtype=float)
            if len(events):
                lords = dasha_lords(f[4], jd + minutes / 1440, events)
                out[4] = sum(a[0] != b[0] for a, b in zip(lords, base_lords))
                out[5] = sum(a != b for a, b in zip(lords, base_lords))
            return out

        for s in SHIFTS:
            changed[s] += diff(s)
        if half[ogid] is not None:
            n_model += 1
            n_model_ev += len(events)
            for delta in rng.uniform(-half[ogid], half[ogid], 20):
                model += diff(delta) / 20
    n = len(people)
    print(f"\nпроверка расчёта: знак лагны не совпал с сохранённым у {mismatch} из {n}")
    print(f"\nB. доля изменившихся при сдвиге (люди: {n}; назначения: {n_ev})\nсдвиг, мин | " + " | ".join(NAMES))
    for s in SHIFTS:
        v = changed[s] / np.array([n] * 4 + [n_ev] * 2)
        print(f"{s:+d} | " + " | ".join(f"{x:.4f}" for x in v))
    v = model / np.array([n_model] * 4 + [n_model_ev] * 2)
    print(f"\nC. ожидаемая доля ошибочных при одном округлении (люди: {n_model}; назначения: {n_model_ev})")
    print(" | ".join(NAMES) + "\n" + " | ".join(f"{x:.4f}" for x in v))

    # D
    rows = json.load(open(os.path.join(os.path.dirname(HERE), "2026-12-17_pattern_scan/train_all.json")))
    print("\nD. семейства опыта 5\nгруппа | проверок | |z| > 2 | доля | наибольшее |z|")
    for name, free in (("не зависят от лагны", True), ("зависят от лагны", False)):
        z = np.array([abs(r["z"]) for r in rows if (("от Луны" in r["feature"]) or ("от Солнца" in r["feature"])) == free])
        print(f"{name} | {len(z)} | {(z > 2).sum()} | {(z > 2).mean():.4f} | {z.max():.2f}")


if __name__ == "__main__":
    main()
