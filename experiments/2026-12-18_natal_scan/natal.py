"""Experiment 12: shared parts. Astro-Databank people with categories and a fast chart calculation under a date shift.

The fast calculation is needed for the control: a person's birth date is replaced by another person's date,
while the time of day and the place stay their own. Graha longitudes come from a daily Swiss Ephemeris table
(Lahiri, true nodes) with linear interpolation; the lagna is computed by formula.
"""
import collections
import datetime
import hashlib
import os
import re
import sys
import xml.etree.ElementTree as ET

import numpy as np
import swisseph as swe

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from engine import ADB_XML, ROOT, _adb_coord  # noqa: E402

swe.set_sid_mode(swe.SIDM_LAHIRI)
BODIES = (swe.SUN, swe.MOON, swe.MARS, swe.MERCURY, swe.JUPITER, swe.VENUS, swe.SATURN, swe.TRUE_NODE)
GRAHAS = ["Солнце", "Луна", "Марс", "Меркурий", "Юпитер", "Венера", "Сатурн", "Раху", "Кету"]
JD0 = swe.julday(1600, 1, 1, 0.0)
JD1 = swe.julday(2027, 1, 1, 0.0)
MIN_GROUP = 300
COLLECTOR = []   # collector of per-person data, filled in load()


class Sky:
    def __init__(self):
        days = int(JD1 - JD0) + 2
        self.table = np.zeros((9, days))
        self.ayan = np.zeros(days)
        for d in range(days):
            for k, body in enumerate(BODIES):
                self.table[k, d] = swe.calc_ut(JD0 + d, body, swe.FLG_MOSEPH | swe.FLG_SIDEREAL)[0][0]
            self.ayan[d] = swe.get_ayanamsa_ut(JD0 + d)
        self.table[8] = (self.table[7] + 180) % 360

    def signs(self, jd, lat, lon):
        """Lagna sign and signs of the nine grahas for jd arrays (any shape); lat, lon of the same shape."""
        t = jd - JD0
        i = np.floor(t).astype(int)
        f = t - i
        a, b = self.table[:, i], self.table[:, i + 1]
        graha = (a + f * ((b - a + 180) % 360 - 180)) % 360
        ayan = self.ayan[i] + f * (self.ayan[i + 1] - self.ayan[i])
        c = (jd - 2451545.0) / 36525
        ramc = np.radians((280.46061837 + 360.98564736629 * (jd - 2451545.0) + 0.000387933 * c * c + lon) % 360)
        eps = np.radians(23.4392911 - 0.0130042 * c)
        asc = np.degrees(np.arctan2(np.cos(ramc), -(np.sin(ramc) * np.cos(eps) + np.tan(np.radians(lat)) * np.sin(eps))))
        lagna = ((asc - ayan) % 360 // 30).astype(int)
        return lagna, (graha // 30).astype(int)


def load():
    """Public people rated AA or A, with time and coordinates. Returns arrays and categories."""
    keys, jd, lat, lon, day, hold = [], [], [], [], [], []
    cats = collections.defaultdict(list)      # group name -> person indices
    for _, e in ET.iterparse(os.path.join(ROOT, ADB_XML)):
        if e.tag != "adb_entry":
            continue
        pub = e.find("public_data")
        bd = pub.find("bdata")
        t = bd.find("sbtime") if bd is not None else None
        place = bd.find("place") if bd is not None else None
        d = bd.find("sbdate") if bd is not None else None
        if (pub.find("datatype").get("sdatatype") == "Public Figure" and pub.findtext("roddenrating") in ("AA", "A")
                and t is not None and t.get("jd_ut") and re.match(r"\d\d:\d\d", t.text or "")
                and place is not None and d is not None and d.get("ccalendar") == "g"):
            la, lo, j = _adb_coord(place.get("slati")), _adb_coord(place.get("slong")), float(t.get("jd_ut"))
            try:
                ordinal = datetime.date(int(d.get("iyear")), int(d.get("imonth")), int(d.get("iday"))).toordinal()
            except ValueError:
                ordinal = None
            if la is not None and lo is not None and abs(la) < 60 and ordinal and JD0 + 400 < j < JD1 - 400:
                n = len(keys)
                key = "adb:" + e.get("adb_id")
                keys.append(key)
                COLLECTOR.append(pub.findtext("scollector") or "")
                jd.append(j); lat.append(la); lon.append(lo); day.append(ordinal)
                hold.append(int(hashlib.sha256(key.encode()).hexdigest(), 16) % 100 < 30)
                names = set()
                for c in e.findall("research_data/categories/category"):
                    parts = [x.strip() for x in (c.text or "").split(":")]
                    if len(parts) >= 2:
                        names.add(" : ".join(parts[:2]))
                    if len(parts) >= 3:
                        names.add(" : ".join(parts[:3]))
                for name in names:
                    cats[name].append(n)
        e.clear()
    return (keys, np.array(jd), np.array(lat), np.array(lon), np.array(day), np.array(hold),
            {k: np.array(v) for k, v in cats.items()})


def features(lagna, graha):
    """Counts along the last (people) axis: 12 lagna signs and 9 x 12 graha houses. Shape (..., 120)."""
    house = (graha - lagna) % 12                       # (9, ..., n)
    out = [(lagna == s).sum(axis=-1) for s in range(12)]
    for g in range(9):
        out += [(house[g] == h).sum(axis=-1) for h in range(12)]
    return np.stack(out, axis=-1)


def label(k):
    return f"лагна в знаке {k + 1}" if k < 12 else f"{GRAHAS[(k - 12) // 12]} в доме {(k - 12) % 12 + 1}"


def scan_group(sky, members, jd, lat, lon, day, permutations, rng):
    """Observed counts and counts under permutations of dates within a group and a 20-year interval."""
    j, la, lo, dd = jd[members], lat[members], lon[members], day[members]
    obs = features(*sky.signs(j, la, lo))
    bins = dd // (365.25 * 20)
    order = [np.flatnonzero(bins == b) for b in np.unique(bins)]
    null = np.zeros((permutations, 120))
    for start in range(0, permutations, 50):
        size = min(50, permutations - start)
        donor = np.tile(dd, (size, 1))
        for idx in order:
            for r in range(size):
                donor[r, idx] = dd[rng.permutation(idx)]
        null[start:start + size] = features(*sky.signs(j + (donor - dd), la, lo))
    return obs, null
