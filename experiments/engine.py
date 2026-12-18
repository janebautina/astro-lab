"""Shared calculation for the experiments: people, events, periods, transits and the permutation control.

The control is the same in all experiments: the whole set of event ages of one person is moved
onto the chart of another person (permutation at the level of people). The event date then equals
"birth of the chart owner plus age". The set of charts, the event ages and the link between
events of one person are preserved; only the link between a chart and its own biography is broken.
"""
import collections
import csv
import hashlib
import json
import os
import re
import xml.etree.ElementTree as ET

import numpy as np
import swisseph as swe

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BATCH = "msgbatch_01CreoGqKbT1Gja4KHyBVFgB"
GRAHAS = ["Солнце", "Луна", "Марс", "Меркурий", "Юпитер", "Венера", "Сатурн", "Раху", "Кету"]
SUN, MOON, MARS, MERCURY, JUPITER, VENUS, SATURN, RAHU, KETU = range(9)
LORD_OF_SIGN = np.array([MARS, VENUS, MERCURY, MOON, SUN, MERCURY, VENUS, MARS, JUPITER, SATURN, SATURN, JUPITER])
DASHA = [(KETU, 7), (VENUS, 20), (SUN, 6), (MOON, 10), (MARS, 7), (RAHU, 18), (JUPITER, 16), (SATURN, 19), (MERCURY, 17)]
NAK = 360 / 27
BIG = 1_000_000.0
SLOTS = 14 * 9

# Event kinds: (kinds from Wikipedia, kinds from Wikidata)
EVENT_TYPES = {
    "appointment": ({"appointment"}, {"position_start"}),
    "award": ({"award"}, {"award"}),
    "marriage": ({"marriage"}, {"marriage"}),
    "child_birth": ({"child_birth"}, {"child_birth"}),
    "misfortune": ({"arrest", "conviction", "imprisonment", "accident", "injury", "attack"}, set()),
    "death": ({"death"}, {"death"}),
}

swe.set_sid_mode(swe.SIDM_LAHIRI)
_FLAGS = swe.FLG_MOSEPH | swe.FLG_SIDEREAL


def split_of(ogid):
    return "holdout" if int(hashlib.sha256(("ogdb:" + ogid).encode()).hexdigest(), 16) % 100 < 30 else "train"


def varga_sign(lon, parts, even_shift):
    """Sign in a divisional chart: for odd signs the count starts from the sign itself, for even signs with a shift."""
    sign = int(lon // 30)
    part = int((lon % 30) // (30 / parts))
    return (sign + part + (even_shift if sign % 2 else 0)) % 12


ADB_XML = "data/raw/adb/unz/adb_export_261214_0930.xml"
ADB_OWN_DEATH = re.compile(r"Death(,| by)|Other Death")
ADB_EVENTS = {"marriage": lambda code: code == "Relationship : Marriage",
              "death": lambda code: bool(ADB_OWN_DEATH.match(code)),
              "child": lambda code: code == "Family : Change in family responsibilities",
              "job": lambda code: code in ("Work : New Job", "Work : Gain social status"),
              "kin_death": lambda code: code.startswith(("Death of Mate", "Death of Father", "Death of Mother",
                                                         "Death of Child", "Death of Sibling")),
              "health": lambda code: code.startswith(("Health", "Mental Health")),
              "crime": lambda code: code.startswith("Crime"),
              "divorce": lambda code: code.startswith("Relationship : Divorce"),
              "money_loss": lambda code: code == "Financial : Lose significant money",
              "prize": lambda code: code == "Work : Prize"}
_HARD = ("kin_death", "health", "crime", "divorce", "money_loss")
ADB_EVENTS["life_hardship"] = lambda code: any(ADB_EVENTS[k](code) for k in _HARD)
ADB_EVENTS["hardship"] = lambda code: bool(ADB_OWN_DEATH.match(code)) or any(ADB_EVENTS[k](code) for k in _HARD)


def _adb_coord(text):
    m = re.match(r"(\d+)([nsew])(\d\d)(\d\d)?$", text or "")
    if not m:
        return None
    value = int(m[1]) + int(m[3]) / 60 + int(m[4] or 0) / 3600
    return -value if m[2] in "sw" else value


def load_adb(part):
    """Public Astro-Databank people rated AA or A who were not found in the Gauquelin database.

    Split into parts: by the hash of the key 'adb:<number>', 30 % go to the holdout, as in the database.
    Returns (keys, charts, events)."""
    known = {r["ADB_ID"] for r in csv.DictReader(
        open(os.path.join(ROOT, "data/interim/adb_ogdb.csv"), encoding="utf-8"), delimiter=";")}
    ids, rows, events = [], [], collections.defaultdict(set)
    for _, e in ET.iterparse(os.path.join(ROOT, ADB_XML)):
        if e.tag != "adb_entry":
            continue
        key = "adb:" + e.get("adb_id")
        pub = e.find("public_data")
        bd = pub.find("bdata")
        t = bd.find("sbtime") if bd is not None else None
        place = bd.find("place") if bd is not None else None
        holdout = int(hashlib.sha256(key.encode()).hexdigest(), 16) % 100 < 30
        if part == "precise":   # both parts together, only times recorded to the minute
            minute = re.match(r"\d\d:(\d\d)", (t.text or "") if t is not None else "")
            holdout = False if minute and int(minute[1]) % 5 else None
        if (pub.find("datatype").get("sdatatype") == "Public Figure" and pub.findtext("roddenrating") in ("AA", "A")
                and e.get("adb_id") not in known and (part == "all" or holdout is (part == "holdout"))
                and t is not None and t.get("jd_ut") and re.match(r"\d\d:\d\d", t.text or "") and place is not None):
            lat, lon, jd = _adb_coord(place.get("slati")), _adb_coord(place.get("slong")), float(t.get("jd_ut"))
            if lat is not None and lon is not None and abs(lat) < 66 and swe.julday(1600, 1, 1) < jd < swe.julday(2026, 1, 1):
                asc = swe.houses_ex(jd, lat, lon, b"W", swe.FLG_SIDEREAL)[1][0]
                grahas = {}
                for name, body in zip(GRAHAS[:8], (swe.SUN, swe.MOON, swe.MARS, swe.MERCURY, swe.JUPITER, swe.VENUS,
                                                   swe.SATURN, swe.TRUE_NODE)):
                    grahas[name] = {"lon": swe.calc_ut(jd, body, _FLAGS)[0][0] % 360}
                grahas["Кету"] = {"lon": (grahas["Раху"]["lon"] + 180) % 360}
                ids.append(key)
                rows.append({"jd_ut": jd, "lagna": {"lon": asc}, "grahas": grahas,
                             "sex": (pub.find("gender").get("csex") or "").upper(),
                             "geo_lon": lon,
                             "venus_retro": swe.calc_ut(jd, swe.VENUS, _FLAGS | swe.FLG_SPEED)[0][3] < 0})
                for x in e.findall("research_data/events/event"):
                    d = x.find("event_data/sbdate")
                    if d is None or d.get("ccalendar") != "g" or not int(d.get("iday") or 0):
                        continue
                    y, m, dd = int(d.get("iyear")), int(d.get("imonth")), int(d.get("iday"))
                    if not (1600 <= y <= 2026 and 1 <= m <= 12 and 1 <= dd <= 31):
                        continue
                    for etype, test in ADB_EVENTS.items():
                        if test(x.get("sevcode")):
                            events[(etype, key)].add(f"{y:04d}-{m:02d}-{dd:02d}")
        e.clear()
    return ids, rows, events


class Data:
    def __init__(self, part):
        """part: 'train' or 'holdout' (main sample), 'new' (independent sample, charts_new.jsonl),
        'adb-train' or 'adb-holdout' (Astro-Databank people who are not in the Gauquelin database)."""
        if part.startswith("adb-"):
            self.qids, rows, self._adb_events = load_adb(part[4:])
            self.ogid_qid = []
            self._finish(rows, part)
            return
        ogdb = {r["OGID"]: r for r in csv.DictReader(
            open(os.path.join(ROOT, "data/raw/ogdb/ogdb-time.csv"), encoding="utf-8"), delimiter=";")}
        matches = [m for m in csv.DictReader(
            open(os.path.join(ROOT, "data/interim/ogdb_wikidata.csv"), encoding="utf-8"), delimiter=";")
            if m["N_CANDIDATES"] == "1"]
        uses = collections.Counter(m["QID"] for m in matches)
        qid_of = {m["OGID"]: m["QID"] for m in matches if uses[m["QID"]] == 1}

        self.qids, self.ogid_qid, rows = [], [], []
        source = "charts_new.jsonl" if part == "new" else "charts.jsonl"
        for line in open(os.path.join(ROOT, "data/interim", source), encoding="utf-8"):
            c = json.loads(line)
            row = ogdb[c["ogid"]]
            wanted = part == "new" or ((row["GQID"] or row["MUID"]) and split_of(c["ogid"]) == part)
            if c["ogid"] in qid_of and wanted:
                self.qids.append(qid_of[c["ogid"]])
                self.ogid_qid.append((c["ogid"], qid_of[c["ogid"]]))
                rows.append(c)
        self._finish(rows, part)

    def _finish(self, rows, part):
        # Astro-Databank contains erroneous event dates: ages above 110 years are dropped.
        self.max_age_days = 110 * 365.25 if part.startswith("adb-") else float("inf")
        n = len(rows)
        self.index = {q: i for i, q in enumerate(self.qids)}
        self.jd = np.array([c["jd_ut"] for c in rows])
        lagna_lon = np.array([c["lagna"]["lon"] for c in rows])
        lon = np.array([[c["grahas"][g]["lon"] for g in GRAHAS] for c in rows])
        self.lagna_lon = lagna_lon
        self.lon = lon
        self.sex = np.array([c.get("sex", "") for c in rows])
        self.geo_lon = np.array([c.get("geo_lon", np.nan) for c in rows])
        self.venus_retro = np.array([bool(c.get("venus_retro", False)) for c in rows])
        self.lagna = (lagna_lon // 30).astype(int)
        self.sign = (lon // 30).astype(int)                                  # sign of each graha
        self.house = (self.sign - self.lagna[:, None]) % 12                   # house of the graha, 0..11
        self.lord_of_house = LORD_OF_SIGN[(self.lagna[:, None] + np.arange(12)) % 12]
        self.lord_sign = np.take_along_axis(self.sign, self.lord_of_house, axis=1)  # sign of the house ruler
        # which houses the graha rules: 12-bit mask
        self.rules_mask = np.zeros((n, 9), dtype=np.int64)
        for h in range(12):
            np.add.at(self.rules_mask, (np.arange(n), self.lord_of_house[:, h]), 1 << h)
        # dashamsha D10 (even signs: count from the 9th) and saptamsha D7 (even signs: count from the 7th)
        self.d10_lagna = np.array([varga_sign(x, 10, 8) for x in lagna_lon])
        self.d7_lagna = np.array([varga_sign(x, 7, 6) for x in lagna_lon])

        # Vimshottari: ends of the antardashas in days from birth, and their rulers
        ends = np.zeros((n, SLOTS))
        self.md_lord = np.zeros((n, SLOTS), dtype=int)
        self.ad_lord = np.zeros((n, SLOTS), dtype=int)
        for i in range(n):
            moon = lon[i, MOON]
            first = int(moon // NAK) % 9
            t = -DASHA[first][1] * 365.25 * ((moon % NAK) / NAK)
            k = 0
            for m in range(14):
                md, years = DASHA[(first + m) % 9]
                for s in range(9):
                    ad, sub = DASHA[(first + m + s) % 9]
                    t += years * sub / 120 * 365.25
                    ends[i, k], self.md_lord[i, k], self.ad_lord[i, k] = t, md, ad
                    k += 1
        self._ends_flat = (ends + np.arange(n)[:, None] * BIG).ravel()
        self._md_flat, self._ad_flat = self.md_lord.ravel(), self.ad_lord.ravel()

        # transits: sign of Jupiter, Saturn and Rahu for each day
        self._jd0 = swe.julday(1550, 1, 1, 12.0)
        days = int(swe.julday(2160, 1, 1, 12.0) - self._jd0)
        self._tr = np.zeros((3, days), dtype=np.int8)
        for d in range(days):
            for k, body in enumerate((swe.JUPITER, swe.SATURN, swe.TRUE_NODE)):
                self._tr[k, d] = int(swe.calc_ut(self._jd0 + d, body, _FLAGS)[0][0] // 30)
        self._events = self._adb_events if part.startswith("adb-") else self._load_events()

    def _load_events(self):
        raw = collections.defaultdict(set)   # (type, qid) -> dates
        wd_kind = {k: t for t, (_, wd) in EVENT_TYPES.items() for k in wd}
        wp_kind = {k: t for t, (wp, _) in EVENT_TYPES.items() for k in wp}
        for r in csv.DictReader(open(os.path.join(ROOT, "data/interim/events.csv"), encoding="utf-8"), delimiter=";"):
            if r["PRECISION"] == "11" and r["KIND"] in wd_kind and r["QID"] in self.index:
                raw[(wd_kind[r["KIND"]], r["QID"])].add(r["DATE"])
        for line in open(os.path.join(ROOT, f"data/interim/extracted/{BATCH}.jsonl"), encoding="utf-8"):
            rec = json.loads(line)
            if rec["id"] not in self.index:
                continue
            for e in rec["events"]:
                if e["kind"] in wp_kind and not e["year_from_context"]:
                    raw[(wp_kind[e["kind"]], rec["id"])].add(e["date"])
        return raw

    def events(self, etype):
        """Returns (indices of people with events, person index for each event, age in days)."""
        owner, age = [], []
        for (t, qid), dates in self._events.items():
            if t != etype or (etype == "death" and len(dates) != 1):
                continue
            i = self.index[qid]
            for d in dates:
                y, m, dd = (int(x) for x in d.split("-"))
                a = swe.julday(y, m, dd, 12.0) - self.jd[i]
                if a > 0 and (a < self.max_age_days):
                    owner.append(i)
                    age.append(a)
        owner, age = np.array(owner), np.array(age)
        people = np.unique(owner)
        return people, owner, age

    def primitives(self, chart, age):
        """For a (chart, age) pair: mahadasha and antardasha rulers, signs of Jupiter, Saturn, Rahu."""
        slot = np.searchsorted(self._ends_flat, age + chart * BIG, side="right")
        day = np.floor(self.jd[chart] + age - self._jd0).astype(int)
        return self._md_flat[slot], self._ad_flat[slot], self._tr[0, day], self._tr[1, day], self._tr[2, day]


def permutation_test(data, etype, stat, permutations, seed):
    """stat(chart, age) -> vector of numbers (hit counts). Returns the observed value and the permutation matrix."""
    people, owner, age = data.events(etype)
    pos = np.searchsorted(people, owner)          # position of the event owner among the people
    observed = stat(owner, age)
    rng = np.random.default_rng(seed)
    null = np.zeros((permutations, len(observed)))
    for k in range(permutations):
        null[k] = stat(people[rng.permutation(len(people))][pos], age)
    return len(people), len(age), observed, null
