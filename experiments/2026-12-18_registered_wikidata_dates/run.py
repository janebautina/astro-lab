"""Registered test of twelve date-only rules from five systems on Wikidata people who are not in
Astro-Databank or the Open Gauquelin Database. Protocol: REGISTRATION.md.

    python run.py --count   numbers of people and events per test after exclusions; no outcome is computed.
    python run.py --check   same code on the Astro-Databank people ALREADY analysed (experiments 14, 15, 17, 18, 19),
                            only to verify that the code runs and gives figures close to the known ones; not a test.
    python run.py           the registered analysis; refuses to run until the file REGISTERED exists here.

Birth times are unknown in Wikidata, so every natal quantity is taken for 12:00 UT of the birth date.
"""
import collections
import csv
import datetime
import glob
import multiprocessing
import os
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET

import numpy as np
import swisseph as swe

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
ROOT = os.path.dirname(EXP)
sys.path.insert(0, os.path.join(ROOT, "astro"))
import bazi  # noqa: E402

ADB_XML = os.path.join(ROOT, "data/raw/adb/unz/adb_export_261214_0930.xml")
PERMUTATIONS = 10_000
CHUNK = 100
SEED = 20270104
THRESHOLD = 0.05 / 12
MATERIAL = 1.02
CHECK, COUNT = "--check" in sys.argv, "--count" in sys.argv
if not CHECK and not COUNT and not os.path.exists(os.path.join(HERE, "REGISTERED")):
    sys.exit("Not registered yet: create the file REGISTERED with the registry URL before running the analysis.")
F = swe.FLG_MOSEPH


# ---------------------------------------------------------------- calendar and daily tables
def jdn(y, m, d):
    """Julian day number of a Gregorian calendar date (integer; equals the Julian date at 12:00 UT)."""
    y, m, d = np.asarray(y, dtype=np.int64), np.asarray(m, dtype=np.int64), np.asarray(d, dtype=np.int64)
    a = (14 - m) // 12
    yy, mm = y + 4800 - a, m + 12 * a - 3
    return d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - yy // 100 + yy // 400 - 32045


FIRST_YEAR = 1700 if CHECK else 1800
DAY0 = int(jdn(FIRST_YEAR, 1, 1))
DAYS = int(jdn(2122, 1, 1)) - DAY0
NATAL_DAYS = int(jdn(2006, 1, 1)) - DAY0
_noon = DAY0 + np.arange(DAYS, dtype=np.float64)                       # Julian date at 12:00 UT of each day
JUP = np.array([swe.calc_ut(t, swe.JUPITER, F)[0][0] for t in _noon], dtype=np.float32)       # tropical longitude
SAT = np.array([swe.calc_ut(t, swe.SATURN, F)[0][0] for t in _noon], dtype=np.float32)
swe.set_sid_mode(swe.SIDM_LAHIRI)
SAT_SIGN = np.array([int(swe.calc_ut(t, swe.SATURN, F | swe.FLG_SIDEREAL)[0][0] // 30) for t in _noon], dtype=np.int8)
LYEAR = bazi.lichun_year(_noon).astype(np.int32)                       # year counted from Lichun
SUN = np.array([swe.calc_ut(t, swe.SUN, F)[0][0] for t in _noon[:NATAL_DAYS]], dtype=np.float32)
VENUS = np.array([swe.calc_ut(t, swe.VENUS, F)[0][0] for t in _noon[:NATAL_DAYS]], dtype=np.float32)


def _moon_sign(t):
    return int(swe.calc_ut(t, swe.MOON, F | swe.FLG_SIDEREAL)[0][0] // 30)


# Sidereal Moon sign that holds for the whole civil day in every time zone (UT from 14 h before 00:00 to 12 h after 24:00);
# -1 when the Moon changes sign inside this window.
MOON_SIGN = np.array([a if a == b else -1 for a, b in ((_moon_sign(t - 0.5 - 14 / 24), _moon_sign(t + 0.5 + 12 / 24))
                                                       for t in _noon[:NATAL_DAYS])], dtype=np.int8)
SADE = np.isin(np.arange(12), [11, 0, 1])


# ---------------------------------------------------------------- people already analysed
def tokens(name):
    s = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode().lower()
    return set(re.findall(r"[a-z]{3,}", s))


def known_people():
    """Birth date -> set of family-name tokens of Astro-Databank and OGDB records born on that date."""
    known = collections.defaultdict(set)
    for _, e in ET.iterparse(ADB_XML):
        if e.tag != "adb_entry":
            continue
        pub = e.find("public_data")
        bd = pub.find("bdata")
        d0 = bd.find("sbdate") if bd is not None else None
        if d0 is not None and d0.get("ccalendar") == "g":
            try:
                born = datetime.date(int(d0.get("iyear")), int(d0.get("imonth")), int(d0.get("iday")))
                known[born.isoformat()] |= tokens((pub.findtext("sflname") or "").split(",")[0])
            except (TypeError, ValueError):
                pass
        e.clear()
    for r in csv.DictReader(open(os.path.join(ROOT, "data/raw/ogdb/ogdb-time.csv"), encoding="utf-8"), delimiter=";"):
        for field in ("DATE", "DATE-UT"):                    # both, since they can differ by one day
            if r[field]:
                known[r[field][:10]] |= tokens(r["FNAME"])
    return known


DATE = re.compile(r'"(\d{4})-(\d\d)-(\d\d)T')


def qid_of(cell):
    return cell.rsplit("/", 1)[-1].rstrip(">")


def label_of(cell):
    return cell.rsplit('"@', 1)[0].strip('"')


def load_wikidata(kind, known, ogdb_qids):
    """Returns ([(birth (y, m, d), [(y, m, d, precision), ...]), ...], exclusion counts) for one kind of event."""
    folder = os.path.join(ROOT, "data/raw/wikidata_" + ("awards" if kind == "award" else kind))
    label = {}
    if kind == "award":
        for path in glob.glob(os.path.join(folder, "*.labels.tsv")):
            for line in open(path, encoding="utf-8").read().split("\n")[1:]:
                if "\t" in line:
                    p, lab = line.split("\t", 1)
                    label[qid_of(p)] = label_of(lab)
    width = {"death": 5, "marriage": 6, "child": 6, "award": 5}[kind]
    births, events = collections.defaultdict(set), collections.defaultdict(set)
    for path in sorted(glob.glob(os.path.join(folder, "[0-9][0-9][0-9][0-9].tsv"))):
        for line in open(path, encoding="utf-8").read().split("\n")[1:]:
            c = line.split("\t")
            if len(c) != width:
                continue
            qid = qid_of(c[0])
            b, t = DATE.match(c[1]), DATE.match(c[2])
            if not b or not t or not c[3].isdigit() or int(c[3]) < 9:
                continue
            births[qid].add(tuple(map(int, b.groups())))
            events[qid].add(tuple(map(int, t.groups())) + (min(int(c[3]), 11),))
            if kind != "award" and c[-1]:
                label[qid] = label_of(c[-1])
    stats = collections.Counter(fetched=len(births))
    people = []
    for qid in sorted(births):
        if len(births[qid]) != 1:
            stats["excluded: more than one birth date"] += 1
            continue
        y, m, d = next(iter(births[qid]))
        same_day = known.get(f"{y:04d}-{m:02d}-{d:02d}")
        if (m, d) == (1, 1):
            stats["excluded: born on 1 January (placeholder dates)"] += 1
        elif qid in ogdb_qids:
            stats["excluded: matched to OGDB by identifier"] += 1
        elif same_day is not None and (qid not in label or tokens(label[qid]) & same_day):
            stats["excluded: same birth date and family name as an ADB or OGDB record, or no English label"] += 1
        else:
            people.append(((y, m, d), sorted(events[qid])))
    stats["people kept"] = len(people)
    return people, stats


def load_check():
    """Already analysed Astro-Databank people: local civil birth date and dated events of the earlier experiments."""
    sys.path.insert(0, EXP)
    import engine
    d = engine.Data("adb-all")
    out = {}
    for kind, name in (("death", "death"), ("marriage", "marriage"), ("child", "child"), ("award", "prize")):
        people = []
        for i, qid in enumerate(d.qids):
            dates = d._events.get((name, qid))
            if dates:
                y, m, dd = swe.revjul(d.jd[i] + d.geo_lon[i] / 360)[:3]
                if y >= FIRST_YEAR and y <= 2005:
                    people.append(((y, m, dd), sorted(tuple(map(int, x.split("-"))) + (11,) for x in dates)))
        out[kind] = (people, collections.Counter({"people kept": len(people)}))
    return out


# ---------------------------------------------------------------- samples per test
AGE = {"death": (0, 110), "marriage": (12, 100), "child": (12, 80), "award": (0, 110)}   # exclusive lower bound for 0


class Sample:
    """People with at least one eligible event, their events, and the natal quantities of each person."""

    def __init__(self, people, kind, by_day, moon_certain=False):
        lo, hi = AGE[kind]
        births, owner, age = [], [], []
        for (y, m, d), evs in people:
            day = int(jdn(y, m, d)) - DAY0
            if moon_certain and MOON_SIGN[day] < 0:
                continue
            if by_day:                                           # distinct day-precise dates, not 1 January
                dates = sorted({e[:3] for e in evs if e[3] == 11 and e[1:3] != (1, 1)})
                if kind == "death" and (len(dates) != 1 or len({e[0] for e in evs}) != 1):
                    continue
                ages = [int(jdn(*e)) - DAY0 - day for e in dates]
                ages = [a for a in ages if max(lo * 365.25, 0.5) <= a < hi * 365.25]
            else:                                                # distinct calendar years
                years = sorted({e[0] for e in evs})
                if kind == "death" and len(years) != 1:
                    continue
                ages = [a for a in (e - y for e in years) if max(lo, 1) <= a < hi]
            if ages:
                owner += [len(births)] * len(ages)
                age += ages
                births.append((y, m, d, day))
        b = np.array(births, dtype=np.int64).reshape(-1, 4)
        order = np.argsort(b[:, 0] // 20, kind="stable")         # people sorted by 20-year birth cohort
        rank = np.empty(len(b), dtype=np.int64)
        rank[order] = np.arange(len(b))
        b = b[order]
        self.n = len(b)
        self.pos = rank[np.array(owner, dtype=np.int64)] if owner else np.zeros(0, dtype=np.int64)
        self.age = np.array(age, dtype=np.int32)
        self.cohort = b[:, 0] // 20
        self.year, self.day = b[:, 0], b[:, 3]
        self.key = (b[:, 0] + b[:, 1] + b[:, 2]) % 9             # birth day + birth month + birth year, mod 9
        self.day_branch = (b[:, 3] + DAY0 + 1) % 12              # branch of the day pillar: (JDN + 49) mod 60 mod 12
        self.lyear = LYEAR[b[:, 3]]
        self.sun, self.venus, self.moon = SUN[b[:, 3]], VENUS[b[:, 3]], MOON_SIGN[b[:, 3]]


def sep(a, b):
    return np.abs((a - b + 180) % 360 - 180)


def personal_year(*remainders):
    """Personal year = 1 + (day + month + event year - 1) mod 9; year 9 has remainder 0."""
    mask = np.isin(np.arange(9), remainders)
    return lambda s, c, age: mask[(s.key[c] + age) % 9]


def harmony(s, c, age):
    return (LYEAR[s.day[c] + age] - 4) % 12 == (13 - s.day_branch[c]) % 12


def clash(s, c, age):
    return (LYEAR[s.day[c] + age] - 4) % 12 == (s.day_branch[c] + 6) % 12


def palace(*numbers):
    mask = np.isin(np.arange(10), numbers)
    return lambda s, c, age: mask[bazi.nine_palace(s.lyear[c], LYEAR[s.day[c] + age])]


def sade_sati(s, c, age):
    return SADE[(SAT_SIGN[s.day[c] + age] - s.moon[c]) % 12]


def saturn_hard(s, c, age):
    x = sep(SAT[s.day[c] + age], s.sun[c])
    return (x <= 5) | (np.abs(x - 90) <= 5) | (x >= 175)


def jupiter_near(point):
    return lambda s, c, age: sep(JUP[s.day[c] + age], getattr(s, point)[c]) <= 8


#        name, kind of event, dated to the day, only people with a certain Moon sign, rule
TESTS = [("W1 death: personal year 9", "death", False, False, personal_year(0)),
         ("W2 marriage: personal year 2 or 6", "marriage", False, False, personal_year(2, 6)),
         ("W3 childbirth: personal year 3 or 6", "child", False, False, personal_year(3, 6)),
         ("W4 marriage: year branch in six-harmony with day branch", "marriage", True, False, harmony),
         ("W5 death: year branch clashes with day branch", "death", True, False, clash),
         ("W6 marriage: nine palaces, palace 4 or 7", "marriage", True, False, palace(4, 7)),
         ("W7 death: nine palaces, palace 1 or 5", "death", True, False, palace(1, 5)),
         ("W8 award: nine palaces, palace 9", "award", True, False, palace(9)),
         ("W9 death: Sade Sati", "death", True, True, sade_sati),
         ("W10 death: Saturn in hard aspect to natal Sun", "death", True, False, saturn_hard),
         ("W11 marriage: Jupiter within 8 deg of natal Venus", "marriage", True, False, jupiter_near("venus")),
         ("W12 award: Jupiter within 8 deg of natal Sun", "award", True, False, jupiter_near("sun"))]


def _chunk(args):
    """Shares of hits for CHUNK reassignments; the generator depends only on (seed, test, variant, chunk)."""
    t, variant, k = args
    s, hit = SAMPLES[t], TESTS[t][4]
    rng = np.random.default_rng([SEED, t, variant, k])
    out = np.empty(CHUNK)
    for i in range(CHUNK):
        perm = rng.permutation(s.n) if variant == 0 else np.lexsort((rng.random(s.n), s.cohort))
        out[i] = hit(s, perm[s.pos], s.age).mean()
    return out


if CHECK:
    DATA = load_check()
else:
    _known = known_people()
    _ogdb = {r["QID"] for r in csv.DictReader(open(os.path.join(ROOT, "data/interim/ogdb_wikidata.csv"), encoding="utf-8"), delimiter=";")}
    DATA = {kind: load_wikidata(kind, _known, _ogdb) for kind in ("death", "marriage", "child", "award")}
print("CODE CHECK on already analysed Astro-Databank people" if CHECK else
      "COUNTS ONLY" if COUNT else "REGISTERED ANALYSIS on Wikidata people")
for kind, (_, stats) in DATA.items():
    print(kind + ": " + "; ".join(f"{k}: {v}" for k, v in stats.items()))
SAMPLES = [Sample(DATA[kind][0], kind, by_day, moon) for _, kind, by_day, moon, _ in TESTS]

if COUNT:
    print("test | people | events")
    for (name, *_), s in zip(TESTS, SAMPLES):
        print(f"{name} | {s.n} | {len(s.age)}")
    sys.exit()

if __name__ == "__main__":
    pool = multiprocessing.get_context("fork").Pool(min(8, os.cpu_count() or 1))
    print(f"threshold p < {THRESHOLD:.5f}; material if observed / expected >= {MATERIAL}")
    print("test | people | events | observed | expected | difference | sd | 95% interval | ratio | p (one-sided) | outcome"
          " | cohort: expected | cohort: p")
    for t, (name, *_) in enumerate(TESTS):
        s = SAMPLES[t]
        obs = TESTS[t][4](s, s.pos, s.age).mean()
        null = np.concatenate(pool.map(_chunk, [(t, 0, k) for k in range(PERMUTATIONS // CHUNK)]))
        null2 = np.concatenate(pool.map(_chunk, [(t, 1, k) for k in range(PERMUTATIONS // CHUNK)]))
        p = (1 + (null >= obs).sum()) / (1 + PERMUTATIONS)
        p2 = (1 + (null2 >= obs).sum()) / (1 + PERMUTATIONS)
        diff, sd, ratio = obs - null.mean(), null.std(), obs / null.mean()
        outcome = "not confirmed" if p >= THRESHOLD else "confirmed" if ratio >= MATERIAL else "detected, below material size"
        print(f"{name} | {s.n} | {len(s.age)} | {obs:.4f} | {null.mean():.4f} | {diff:+.4f} | {sd:.4f} | "
              f"{diff - 1.96 * sd:+.4f} to {diff + 1.96 * sd:+.4f} | {ratio:.3f} | {p:.4f} | {outcome} | "
              f"{null2.mean():.4f} | {p2:.4f}", flush=True)
