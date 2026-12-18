"""Registered replication of date-only rules on records not used in any earlier analysis.

Protocol: REGISTRATION.md (English, the text submitted to the registry) and PREREG.md (Russian).

    python run.py --check   runs the same code on the people ALREADY analysed in experiments 15, 17 and 19,
                            only to verify that the code reproduces known numbers; not a test.
    python run.py           the registered analysis; refuses to run until the file REGISTERED (containing
                            the registry URL) exists in this folder.
"""
import collections
import csv
import datetime
import os
import sys
import xml.etree.ElementTree as ET

import numpy as np
import swisseph as swe

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
ROOT = os.path.dirname(EXP)
sys.path.insert(0, EXP)
sys.path.insert(0, os.path.join(ROOT, "astro"))
import bazi  # noqa: E402
import engine  # noqa: E402

PERMUTATIONS = 10_000
SEED = 20270101
CHECK = "--check" in sys.argv
if not CHECK and not os.path.exists(os.path.join(HERE, "REGISTERED")):
    sys.exit("Not registered yet: create the file REGISTERED with the registry URL before running the analysis.")

EPOCH = datetime.date(1970, 1, 1).toordinal()
O0 = datetime.date(1700, 1, 1).toordinal()
O1 = datetime.date(2027, 1, 1).toordinal()
F = swe.FLG_MOSEPH
SATURN = np.array([swe.calc_ut(o + 1721425.0, swe.SATURN, F)[0][0] for o in range(O0, O1)])   # noon UT of each day


def year_of(ordinal):
    return (np.asarray(ordinal) - EPOCH).astype("datetime64[D]").astype("datetime64[Y]").astype(int) + 1970


def load():
    """Returns a list of people: (source, birth ordinal, {event type: [event ordinals]})."""
    used = set(engine.Data("adb-all").qids)
    known = {r["ADB_ID"] for r in csv.DictReader(open(os.path.join(ROOT, "data/interim/adb_ogdb.csv"), encoding="utf-8"), delimiter=";")}
    kinds = {"marriage": "marriage", "death": "death", "prize": "prize"}
    people = []
    for _, e in ET.iterparse(os.path.join(ROOT, engine.ADB_XML)):
        if e.tag != "adb_entry":
            continue
        key, pub = "adb:" + e.get("adb_id"), e.find("public_data")
        wanted = (key in used) if CHECK else (key not in used and e.get("adb_id") not in known)
        bd = pub.find("bdata")
        d0 = bd.find("sbdate") if bd is not None else None
        if (pub.find("datatype").get("sdatatype") == "Public Figure" and wanted and d0 is not None
                and d0.get("ccalendar") == "g" and int(d0.get("iday") or 0) and int(d0.get("iyear") or 0) >= 1700):
            try:
                born = datetime.date(int(d0.get("iyear")), int(d0.get("imonth")), int(d0.get("iday"))).toordinal()
            except ValueError:
                born = None
            ev = collections.defaultdict(set)
            for x in e.findall("research_data/events/event"):
                d = x.find("event_data/sbdate")
                if d is None or d.get("ccalendar") != "g" or not int(d.get("iday") or 0):
                    continue
                try:
                    when = datetime.date(int(d.get("iyear")), int(d.get("imonth")), int(d.get("iday"))).toordinal()
                except ValueError:
                    continue
                for etype in kinds:
                    if engine.ADB_EVENTS[etype](x.get("sevcode")):
                        ev[etype].add(when)
            if born is not None and ev:
                people.append(("adb", born, ev))
        e.clear()
    if not CHECK:
        local = {r["OGID"]: (r["DATE"] or r["DATE-UT"])[:10] for r in csv.DictReader(
            open(os.path.join(ROOT, "data/raw/ogdb/ogdb-time.csv"), encoding="utf-8"), delimiter=";")}
        for part in ("train", "holdout"):
            d = engine.Data(part)
            ogid = {q: o for o, q in d.ogid_qid}
            per = collections.defaultdict(lambda: collections.defaultdict(set))
            for (t, q), dates in d._events.items():
                if t in ("marriage", "death", "award"):
                    for s in dates:
                        try:
                            per[q]["prize" if t == "award" else t].add(datetime.date(*map(int, s.split("-"))).toordinal())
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
dates = [datetime.date.fromordinal(int(o)) for o in born]
dm = np.array([x.day + x.month for x in dates])
day_branch = ((born + 1721425 + 49) % 60) % 12
sun = np.array([swe.calc_ut(o + 1721425.0, swe.SUN, F)[0][0] for o in born])
print(("CODE CHECK on already analysed people" if CHECK else "REGISTERED ANALYSIS") +
      f": people with events {len(people)} (ADB {int(source.sum())}, OGDB {int((~source).sum())})")


def personal_year(hit):
    mask = np.isin(np.arange(10), hit)
    return lambda who, when: mask[1 + (dm[who] + year_of(when) - 1) % 9]


def branch_clash(who, when):
    return (bazi.lichun_year(when + 1721425.0) - 4) % 12 == (day_branch[who] + 6) % 12


def saturn_sun(who, when):
    s = np.abs((SATURN[when - O0] - sun[who] + 180) % 360 - 180)
    return (s <= 5) | (np.abs(s - 90) <= 5) | (s >= 175)


TESTS = [("R1 marriage, personal year 2 or 6", "marriage", personal_year((2, 6))),
         ("R2 death, personal year 9", "death", personal_year((9,))),
         ("R3 prize or award, personal year 8", "prize", personal_year((8,))),
         ("R4 death, year branch clashes with day branch", "death", branch_clash),
         ("R5 death, Saturn in hard aspect to natal Sun", "death", saturn_sun)]
rng = np.random.default_rng(SEED)
print("test | people | events | observed | expected | difference | sd | 95% interval | p (one-sided)")
for name, etype, hit in TESTS:
    owner, delta = [], []
    for i, (_, b, ev) in enumerate(people):
        got = sorted(ev.get(etype, ()))
        if etype == "death" and len(got) != 1:
            continue
        for when in got:
            if 0 < when - b < 110 * 365.25 and O0 <= when < O1:
                owner.append(i)
                delta.append(when - b)
    owner, delta = np.array(owner), np.array(delta)
    who = np.unique(owner)
    pos = np.searchsorted(who, owner)
    blocks = [np.flatnonzero(source[who]), np.flatnonzero(~source[who])]

    def share(chart):
        when = born[chart] + delta
        ok = (when >= O0) & (when < O1)
        return hit(chart[ok], when[ok]).mean()

    obs = share(owner)
    null = np.zeros(PERMUTATIONS)
    for r in range(PERMUTATIONS):
        perm = np.arange(len(who))
        for g in blocks:
            perm[g] = g[rng.permutation(len(g))]
        null[r] = share(who[perm][pos])
    p = (1 + (null >= obs).sum()) / (1 + PERMUTATIONS)
    diff, sd = obs - null.mean(), null.std()
    print(f"{name} | {len(who)} | {len(delta)} | {obs:.4f} | {null.mean():.4f} | {diff:+.4f} | {sd:.4f} | "
          f"{diff - 1.96 * sd:+.4f} to {diff + 1.96 * sd:+.4f} | {p:.4f}", flush=True)
