"""Charts for Astro-Databank people and links to the Gauquelin database.

1. Column persons.merged_into: for an Astro-Databank record it points to the record of the same person
   from the Gauquelin database (pairs from data/interim/adb_ogdb.csv). The Gauquelin record stays primary:
   Wikidata and the Wikipedia events are attached to it.
2. Charts (Swiss Ephemeris, Lahiri, true nodes) for public people with time and coordinates.
   Universal time is taken from the source's jd_ut field. Output: table charts, time_basis = 'adb'.

Run:  python scripts/compute_charts_adb.py data/raw/adb/unz/adb_export_261214_0930.xml
"""
import csv
import os
import sys
import xml.etree.ElementTree as ET

import swisseph as swe

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "astro"))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import chart  # noqa: E402
from load_adb import coord  # noqa: E402
from load_all import GRAHAS, person_ids  # noqa: E402
from load_rest import send  # noqa: E402


def main():
    by_key, _ = person_ids()
    links = [{"id": by_key["adb:" + r["ADB_ID"]], "merged_into": by_key["ogdb:" + r["OGID"]]}
             for r in csv.DictReader(open(os.path.join(ROOT, "data/interim/adb_ogdb.csv"), encoding="utf-8"), delimiter=";")
             if "adb:" + r["ADB_ID"] in by_key and "ogdb:" + r["OGID"] in by_key]
    with open(os.path.join(ROOT, "data/interim/adb_links.sql"), "w", encoding="utf-8") as f:
        f.write("update persons p set merged_into = v.target from (values "
                + ",".join(f"({x['id']},{x['merged_into']})" for x in links)
                + ") v(id, target) where p.id = v.id;\n")
    print("связей", len(links))

    rows = []
    for _, e in ET.iterparse(sys.argv[1]):
        if e.tag != "adb_entry":
            continue
        pid = by_key.get("adb:" + e.get("adb_id"))
        bd = e.find("public_data/bdata")
        t = bd.find("sbtime") if bd is not None else None
        place = bd.find("place") if bd is not None else None
        if pid is not None and t is not None and t.get("jd_ut") and ":" in (t.text or "") and place is not None:
            lat, lon = coord(place.get("slati")), coord(place.get("slong"))
            jd = float(t.get("jd_ut"))
            if lat is not None and lon is not None and abs(lat) < 66:
                pos = chart.positions(jd)
                asc = swe.houses_ex(jd, lat, lon, b"W", swe.FLG_SIDEREAL)[1][0]
                y, m, d, h = swe.revjul(jd, swe.GREG_CAL)
                sec = round(h * 3600)
                if sec >= 86400:   # rounding to midnight
                    sec = 86399
                rows.append({"person_id": pid, "time_basis": "adb",
                             "birth_ut": f"{y:04d}-{m:02d}-{d:02d}T{sec // 3600:02d}:{sec % 3600 // 60:02d}:{sec % 60:02d}",
                             "jd_ut": jd, "lat": lat, "lon": lon, "ayanamsa": round(swe.get_ayanamsa_ut(jd), 4),
                             "lagna_lon": round(asc, 4), "graha_lon": [round(pos[g][0], 4) for g in GRAHAS],
                             "graha_retrograde": [bool(pos[g][1]) for g in GRAHAS]})
        e.clear()
    for i in range(0, len(rows), 5000):
        send("charts", rows[i:i + 5000], "person_id")
    print("карт", len(rows))


if __name__ == "__main__":
    main()
