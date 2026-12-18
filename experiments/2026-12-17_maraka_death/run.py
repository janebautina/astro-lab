"""Experiment 1: death in maraka periods. Rule and criteria: PREREG.md in this folder.

Run:  python experiments/2026-12-17_maraka_death/run.py train
      python experiments/2026-12-17_maraka_death/run.py holdout V1   (once, the chosen variant)
"""
import collections
import csv
import datetime
import hashlib
import json
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BATCH = "msgbatch_01CreoGqKbT1Gja4KHyBVFgB"
PERMUTATIONS = 10_000
SEED = 20261217
LORDS = ["Марс", "Венера", "Меркурий", "Луна", "Солнце", "Меркурий",
         "Венера", "Марс", "Юпитер", "Сатурн", "Сатурн", "Юпитер"]  # sign rulers, starting from Aries


def split_of(ogid):
    return "holdout" if int(hashlib.sha256(("ogdb:" + ogid).encode()).hexdigest(), 16) % 100 < 30 else "train"


def death_dates():
    deaths = collections.defaultdict(set)
    for r in csv.DictReader(open(os.path.join(ROOT, "data/interim/events.csv"), encoding="utf-8"), delimiter=";"):
        if r["KIND"] == "death" and r["PRECISION"] == "11":
            deaths[r["QID"]].add(r["DATE"])
    for line in open(os.path.join(ROOT, f"data/interim/extracted/{BATCH}.jsonl"), encoding="utf-8"):
        rec = json.loads(line)
        for e in rec["events"]:
            if e["kind"] == "death" and not e["year_from_context"]:
                deaths[rec["id"]].add(e["date"])
    return deaths


def marakas(c):
    lagna = c["lagna"]["sign"]
    out = {LORDS[(lagna + 1) % 12], LORDS[(lagna + 6) % 12]}
    out |= {name for name, g in c["grahas"].items() if g["house"] in (2, 7)}
    return out


def load(part):
    ogdb = {r["OGID"]: r for r in csv.DictReader(
        open(os.path.join(ROOT, "data/raw/ogdb/ogdb-time.csv"), encoding="utf-8"), delimiter=";")}
    matches = [m for m in csv.DictReader(
        open(os.path.join(ROOT, "data/interim/ogdb_wikidata.csv"), encoding="utf-8"), delimiter=";")
        if m["N_CANDIDATES"] == "1"]
    uses = collections.Counter(m["QID"] for m in matches)
    qid_of = {m["OGID"]: m["QID"] for m in matches if uses[m["QID"]] == 1}
    deaths = death_dates()
    people = []
    for line in open(os.path.join(ROOT, "data/interim/charts.jsonl"), encoding="utf-8"):
        c = json.loads(line)
        ogid = c["ogid"]
        row = ogdb[ogid]
        if ogid not in qid_of or not (row["GQID"] or row["MUID"]) or split_of(ogid) != part:
            continue
        dd = deaths.get(qid_of[ogid], set())
        if len(dd) != 1:
            continue
        born = datetime.datetime.fromisoformat(c["birth_ut"])
        # Noon of the day of death in universal time: the hour of death is unknown.
        age = (datetime.datetime.fromisoformat(next(iter(dd)) + "T12:00:00") - born).total_seconds() / 86400
        if age <= 0:
            continue
        m = marakas(c)
        day = lambda s: (datetime.datetime.fromisoformat(s) - born).total_seconds() / 86400  # noqa: E731
        md = [(day(e), lord in m) for lvl, lord, s, e in c["dasha"] if lvl == 1]
        ad = [(day(e), lord.split("/")[1] in m) for lvl, lord, s, e in c["dasha"] if lvl == 2]
        people.append((age, md, ad))
    return people


def matrix(periods, width):
    ends = np.full((len(periods), width), np.inf)
    flags = np.zeros((len(periods), width), dtype=bool)
    for i, p in enumerate(periods):
        ends[i, :len(p)] = [e for e, _ in p]
        flags[i, :len(p)] = [f for _, f in p]
    return ends, flags


def hits(ends, flags, ages):
    idx = (ends <= ages[:, None]).sum(axis=1)
    idx = np.minimum(idx, flags.shape[1] - 1)
    return flags[np.arange(len(ages)), idx]


def main():
    part = sys.argv[1]
    only = sys.argv[2] if len(sys.argv) > 2 else None
    if part == "holdout" and only not in ("V1", "V2", "V3"):
        sys.exit("На отложенной части проверяется один выбранный вариант: holdout V1|V2|V3")
    people = load(part)
    ages = np.array([p[0] for p in people])
    md_e, md_f = matrix([p[1] for p in people], max(len(p[1]) for p in people))
    ad_e, ad_f = matrix([p[2] for p in people], max(len(p[2]) for p in people))

    def stats(a):
        h_md, h_ad = hits(md_e, md_f, a), hits(ad_e, ad_f, a)
        return {"V1": h_ad.mean(), "V2": h_md.mean(), "V3": (h_md & h_ad).mean()}

    observed = stats(ages)
    rng = np.random.default_rng(SEED)
    null = collections.defaultdict(list)
    for _ in range(PERMUTATIONS):
        for k, v in stats(rng.permutation(ages)).items():
            null[k].append(v)
    print(f"часть: {part}; людей: {len(people)}; перестановок: {PERMUTATIONS}")
    print("вариант | наблюдаемая доля | средняя при перестановках | разность | p")
    for k in ("V1", "V2", "V3"):
        if only and k != only:
            continue
        n = np.array(null[k])
        p = (1 + (n >= observed[k]).sum()) / (1 + PERMUTATIONS)
        print(f"{k} | {observed[k]:.4f} | {n.mean():.4f} | {observed[k] - n.mean():+.4f} | {p:.4f}")


if __name__ == "__main__":
    main()
