"""Registered test of rules from four systems on Open Gauquelin Database people, on whom these rules
were never computed. Protocol: REGISTRATION.md.

    python run.py --check   same code on the Astro-Databank people ALREADY analysed (experiments 14, 15, 17, 19),
                            only to verify that the code reproduces known numbers; not a test.
    python run.py           the registered analysis; refuses to run until the file REGISTERED exists here.
"""
import csv
import datetime
import json
import os
import sys

import numpy as np
import swisseph as swe

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
ROOT = os.path.dirname(EXP)
sys.path.insert(0, EXP)
sys.path.insert(0, os.path.join(ROOT, "astro"))
import bazi  # noqa: E402
import engine  # noqa: E402
from engine import MOON  # noqa: E402

PERMUTATIONS = 10_000
SEED = 20270102
CHECK = "--check" in sys.argv
if not CHECK and not os.path.exists(os.path.join(HERE, "REGISTERED")):
    sys.exit("Not registered yet: create the file REGISTERED with the registry URL before running the analysis.")
F = swe.FLG_MOSEPH

OGDB = {r["OGID"]: r for r in csv.DictReader(open(os.path.join(ROOT, "data/raw/ogdb/ogdb-time.csv"), encoding="utf-8"), delimiter=";")}
if CHECK:
    d = engine.Data("adb-all")
    geo = d.geo_lon
    local = [datetime.date(*swe.revjul(j + lo / 360)[:3]) for j, lo in zip(d.jd, geo)]      # local mean date
    NAMES = {"marriage": "marriage", "death": "death", "hard": "life_hardship", "job": "job", "prize": "prize", "child": "child"}
else:
    engine.split_of = lambda ogid: "all"                       # both parts of the OGDB sample together
    d = engine.Data("all")
    lon_of = {}
    for line in open(os.path.join(ROOT, "data/interim/charts.jsonl"), encoding="utf-8"):
        c = json.loads(line)
        lon_of[c["ogid"]] = c["lon"]
    geo = np.array([lon_of[o] for o, _ in d.ogid_qid])
    local = [datetime.date(*map(int, (OGDB[o]["DATE"] or OGDB[o]["DATE-UT"])[:10].split("-"))) for o, _ in d.ogid_qid]
    NAMES = {"marriage": "marriage", "death": "death", "hard": "misfortune", "job": "appointment", "prize": "award", "child": "child_birth"}
n = len(d.qids)
print(("CODE CHECK on already analysed Astro-Databank people" if CHECK else "REGISTERED ANALYSIS on OGDB people") + f": {n} people")

T0 = swe.julday(1550, 1, 1, 0.0)
days = int(swe.julday(2140, 1, 1, 0.0) - T0)
jup = np.array([swe.calc_ut(T0 + k, swe.JUPITER, F)[0][0] for k in range(days)])
sat = np.array([swe.calc_ut(T0 + k, swe.SATURN, F)[0][0] for k in range(days)])
sun = np.array([swe.calc_ut(j, swe.SUN, F)[0][0] for j in d.jd])
moon = np.array([swe.calc_ut(j, swe.MOON, F)[0][0] for j in d.jd])
venus = np.array([swe.calc_ut(j, swe.VENUS, F)[0][0] for j in d.jd])
asc = (d.lagna_lon + np.array([swe.get_ayanamsa_ut(j) for j in d.jd])) % 360
armc = np.radians([(swe.sidtime(j) * 15 + lo) % 360 for j, lo in zip(d.jd, geo)])
eps = np.radians(23.4392911 - 0.0130042 * (d.jd - 2451545.0) / 36525)
mc = np.degrees(np.arctan2(np.sin(armc), np.cos(armc) * np.cos(eps))) % 360
desc = (asc + 180) % 360
_, day_branch = bazi.day_pillar(d.jd, geo)
dm = np.array([x.day + x.month for x in local])
SADE = np.isin(np.arange(12), [11, 0, 1])


def sep(a, b):
    return np.abs((a - b + 180) % 360 - 180)


def sade_sati(chart, age):
    saturn_sign = d.primitives(chart, age)[3]
    return SADE[(saturn_sign - d.sign[chart, MOON]) % 12]


def harmony(chart, age):
    return bazi.year_pillar(d.jd[chart] + age)[1] == bazi.six_harmony(day_branch[chart])


def clash(chart, age):
    return bazi.year_pillar(d.jd[chart] + age)[1] == bazi.clash(day_branch[chart])


def jupiter_near(*points):
    def hit(chart, age):
        t = jup[np.floor(d.jd[chart] + age - T0).astype(int)]
        out = np.zeros(len(chart), dtype=bool)
        for p in points:
            out |= sep(t, p[chart]) <= 8
        return out
    return hit


def saturn_hard(chart, age):
    t = sat[np.floor(d.jd[chart] + age - T0).astype(int)]
    out = np.zeros(len(chart), dtype=bool)
    for p in (sun, moon):
        s = sep(t, p[chart])
        out |= (s <= 5) | (np.abs(s - 90) <= 5) | (s >= 175)
    return out


def personal_year(*numbers):
    mask = np.isin(np.arange(10), numbers)

    def hit(chart, age):
        year = (np.floor(d.jd[chart] + age - 2440587.5).astype("datetime64[D]").astype("datetime64[Y]").astype(int) + 1970)
        return mask[1 + (dm[chart] + year - 1) % 9]
    return hit


TESTS = [("G1 death: Sade Sati", "death", sade_sati),
         ("G2 misfortune: Sade Sati", "hard", sade_sati),
         ("G3 marriage: year branch in harmony with day branch", "marriage", harmony),
         ("G4 misfortune: year branch clashes with day branch", "hard", clash),
         ("G5 marriage: Jupiter within 8 deg of natal Venus or descendant", "marriage", jupiter_near(venus, desc)),
         ("G6 misfortune: Saturn in hard aspect to natal Sun or Moon", "hard", saturn_hard),
         ("G7 appointment: Jupiter within 8 deg of natal midheaven or Sun", "job", jupiter_near(mc, sun)),
         ("G8 award: Jupiter within 8 deg of natal midheaven or Sun", "prize", jupiter_near(mc, sun)),
         ("G9 childbirth: personal year 3 or 6", "child", personal_year(3, 6)),
         ("G10 appointment: personal year 1 or 8", "job", personal_year(1, 8)),
         ("G11 misfortune: personal year 9", "hard", personal_year(9))]
HEAD = "test | people | events | observed | expected | difference | sd | 95% interval | p (one-sided)"
print(HEAD)
for name, kind, hit in TESTS:
    people, events, obs, null = engine.permutation_test(d, NAMES[kind], lambda c, a: np.array([hit(c, a).mean()]), PERMUTATIONS, SEED)
    obs, null = obs[0], null[:, 0]
    p = (1 + (null >= obs).sum()) / (1 + PERMUTATIONS)
    diff, sd = obs - null.mean(), null.std()
    print(f"{name} | {people} | {events} | {obs:.4f} | {null.mean():.4f} | {diff:+.4f} | {sd:.4f} | "
          f"{diff - 1.96 * sd:+.4f} to {diff + 1.96 * sd:+.4f} | {p:.4f}", flush=True)

if not CHECK:
    # Career and life path number: all timed OGDB records of the occupation, Gregorian births
    rng = np.random.default_rng(SEED)
    print("\n" + HEAD.replace("events", "-"))
    for name, occupation, number in (("C1 politicians: life path 1", "politician", 1), ("C2 actors: life path 3", "actor", 3),
                                     ("C3 scientists: life path 7", "scientist", 7), ("C4 executives: life path 8", "executive", 8)):
        ymd = np.array([[int(x) for x in (r["DATE"] or r["DATE-UT"])[:10].split("-")] for r in OGDB.values()
                        if occupation in r["OCCU"].split("+") and int((r["DATE"] or r["DATE-UT"])[:4]) >= 1583])
        digits = lambda v: sum((v // 10 ** k) % 10 for k in range(4))          # noqa: E731
        year_sum, day_month = digits(ymd[:, 0]), digits(ymd[:, 1]) + digits(ymd[:, 2])
        share = lambda dmv: (1 + (year_sum + dmv - 1) % 9 == number).mean()    # noqa: E731
        obs = share(day_month)
        null = np.array([share(day_month[rng.permutation(len(ymd))]) for _ in range(PERMUTATIONS)])
        p = (1 + (null >= obs).sum()) / (1 + PERMUTATIONS)
        diff, sd = obs - null.mean(), null.std()
        print(f"{name} | {len(ymd)} | - | {obs:.4f} | {null.mean():.4f} | {diff:+.4f} | {sd:.4f} | "
              f"{diff - 1.96 * sd:+.4f} to {diff + 1.96 * sd:+.4f} | {p:.4f}", flush=True)
