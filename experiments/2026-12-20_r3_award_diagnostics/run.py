"""Post-hoc diagnostics of test R3 of experiment 21 (prizes and awards in personal year 8).

NOT preregistered. Written on 20 December 2026, after the registered result, to check whether the one test
that passed its threshold could be produced by the structure of the award data rather than by the rule:
awards shared by many people on one date (ceremonies), awards repeated within a year, people with many awards,
and single years that carry the excess.

Same people, events and permutation scheme as experiments/2026-12-18_registered_replication/run.py
(charts reassigned within source, each event keeps the age at which it happened).
"""
import collections
import csv
import datetime
import os
import sys
import xml.etree.ElementTree as ET

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
ROOT = os.path.dirname(EXP)
sys.path.insert(0, EXP)
import engine  # noqa: E402

PERMUTATIONS = 10_000
SEED = 20261220
EPOCH = datetime.date(1970, 1, 1).toordinal()
O0 = datetime.date(1700, 1, 1).toordinal()
O1 = datetime.date(2027, 1, 1).toordinal()


def year_of(ordinal):
    return (np.asarray(ordinal) - EPOCH).astype("datetime64[D]").astype("datetime64[Y]").astype(int) + 1970


def load():
    """Copy of load() in the registered script, prizes only, registered (not --check) branch."""
    used = set(engine.Data("adb-all").qids)
    known = {r["ADB_ID"] for r in csv.DictReader(open(os.path.join(ROOT, "data/interim/adb_ogdb.csv"), encoding="utf-8"), delimiter=";")}
    people = []
    for _, e in ET.iterparse(os.path.join(ROOT, engine.ADB_XML)):
        if e.tag != "adb_entry":
            continue
        key, pub = "adb:" + e.get("adb_id"), e.find("public_data")
        wanted = key not in used and e.get("adb_id") not in known
        bd = pub.find("bdata")
        d0 = bd.find("sbdate") if bd is not None else None
        if (pub.find("datatype").get("sdatatype") == "Public Figure" and wanted and d0 is not None
                and d0.get("ccalendar") == "g" and int(d0.get("iday") or 0) and int(d0.get("iyear") or 0) >= 1700):
            try:
                born = datetime.date(int(d0.get("iyear")), int(d0.get("imonth")), int(d0.get("iday"))).toordinal()
            except ValueError:
                born = None
            ev = set()
            for x in e.findall("research_data/events/event"):
                d = x.find("event_data/sbdate")
                if d is None or d.get("ccalendar") != "g" or not int(d.get("iday") or 0):
                    continue
                try:
                    when = datetime.date(int(d.get("iyear")), int(d.get("imonth")), int(d.get("iday"))).toordinal()
                except ValueError:
                    continue
                if engine.ADB_EVENTS["prize"](x.get("sevcode")):
                    ev.add(when)
            if born is not None and ev:
                people.append(("adb", born, ev))
        e.clear()
    local = {r["OGID"]: (r["DATE"] or r["DATE-UT"])[:10] for r in csv.DictReader(
        open(os.path.join(ROOT, "data/raw/ogdb/ogdb-time.csv"), encoding="utf-8"), delimiter=";")}
    for part in ("train", "holdout"):
        d = engine.Data(part)
        ogid = {q: o for o, q in d.ogid_qid}
        per = collections.defaultdict(set)
        for (t, q), dates in d._events.items():
            if t == "award":
                for s in dates:
                    try:
                        per[q].add(datetime.date(*map(int, s.split("-"))).toordinal())
                    except ValueError:
                        pass
        for q, ev in per.items():
            y, m, dd = map(int, local[ogid[q]].split("-"))
            if y >= 1700:
                people.append(("ogdb", datetime.date(y, m, dd).toordinal(), ev))
    return people


people = load()
source = np.array([p[0] == "adb" for p in people])
born = np.array([p[1] for p in people])
dm = np.array([x.day + x.month for x in (datetime.date.fromordinal(int(o)) for o in born)])

owner, when_all = [], []
for i, (_, b, ev) in enumerate(people):
    for w in sorted(ev):
        if 0 < w - b < 110 * 365.25 and O0 <= w < O1:
            owner.append(i)
            when_all.append(w)
owner, when_all = np.array(owner), np.array(when_all)
year_all = year_of(when_all)
hit_all = (1 + (dm[owner] + year_all - 1) % 9) == 8
print(f"prize events {len(owner)}, people {len(np.unique(owner))} (registered run: 5081 events, 2235 people)")


def test(name, keep, rng):
    """R3 on a subset of events (boolean mask over all events), same permutation scheme."""
    o, delta = owner[keep], (when_all - born[owner])[keep]
    who = np.unique(o)
    pos = np.searchsorted(who, o)
    blocks = [np.flatnonzero(source[who]), np.flatnonzero(~source[who])]

    def share(chart):
        w = born[chart] + delta
        ok = (w >= O0) & (w < O1)
        return ((1 + (dm[chart[ok]] + year_of(w[ok]) - 1) % 9) == 8).mean()

    obs = share(o)
    null = np.zeros(PERMUTATIONS)
    for r in range(PERMUTATIONS):
        perm = np.arange(len(who))
        for g in blocks:
            perm[g] = g[rng.permutation(len(g))]
        null[r] = share(who[perm][pos])
    p = (1 + (null >= obs).sum()) / (1 + PERMUTATIONS)
    print(f"{name} | {len(who)} | {len(o)} | {obs:.4f} | {null.mean():.4f} | {obs - null.mean():+.4f} | {p:.4f}", flush=True)


rng = np.random.default_rng(SEED)
date_count = collections.Counter(when_all.tolist())
shared = np.array([date_count[w] > 1 for w in when_all])
first_in_year = np.zeros(len(owner), dtype=bool)
seen = set()
for k, (i, y) in enumerate(zip(owner, year_all)):
    if (i, y) not in seen:
        seen.add((i, y))
        first_in_year[k] = True
first_of_person = np.zeros(len(owner), dtype=bool)
first_of_person[np.unique(owner, return_index=True)[1]] = True
n_per_person = collections.Counter(owner.tolist())
few = np.array([n_per_person[i] <= 5 for i in owner])

print("\n## Structure of the award data")
print(f"events on a date shared with another event: {int(shared.sum())} of {len(owner)}")
print(f"largest number of events on one date: {max(date_count.values())}")
print(f"events that repeat a year already counted for the same person: {int((~first_in_year).sum())}")
print(f"people with more than 5 award events: {sum(1 for v in n_per_person.values() if v > 5)}, "
      f"carrying {sum(v for v in n_per_person.values() if v > 5)} events")
print(f"share in personal year 8: shared dates {hit_all[shared].mean():.4f} (n {int(shared.sum())}), "
      f"unique dates {hit_all[~shared].mean():.4f} (n {int((~shared).sum())})")
print(f"share of events in even years {np.mean(year_all % 2 == 0):.4f}; in Olympic years (year % 4 == 0) {np.mean(year_all % 4 == 0):.4f}")

print("\n## Years carrying the excess: hits minus 1/9 of events, top 10")
by_year = collections.defaultdict(lambda: [0, 0])
for y, h in zip(year_all, hit_all):
    by_year[int(y)][0] += 1
    by_year[int(y)][1] += int(h)
excess = sorted(((h - n / 9, y, n, h) for y, (n, h) in by_year.items()), reverse=True)
print("year | events | hits | excess")
for e, y, n, h in excess[:10]:
    print(f"{y} | {n} | {h} | {e:+.1f}")
total = sum(e for e, *_ in excess)
print(f"total excess {total:+.1f} hits; top 10 years carry {sum(e for e, *_ in excess[:10]):+.1f}")

print("\n## R3 on subsets (10,000 permutations each, same scheme as the registered test)")
print("subset | people | events | observed | expected | difference | p (one-sided)")
test("all events (reproduction)", np.ones(len(owner), dtype=bool), rng)
test("ADB only", source[owner], rng)
test("OGDB only", ~source[owner], rng)
test("dates not shared with another event", ~shared, rng)
test("one event per person and year", first_in_year, rng)
test("first award of each person only", first_of_person, rng)
test("people with at most 5 award events", few, rng)
top_years = {y for _, y, _, _ in excess[:10]}
test("without the 10 years with the largest excess", ~np.isin(year_all, list(top_years)), rng)
