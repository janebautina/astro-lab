"""Experiment 11: building an independent sample of marriages. Definitions: PREREG.md in this folder."""
import collections
import csv
import datetime
import json
import os
import re
import sys
import xml.etree.ElementTree as ET

import swisseph as swe

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import engine  # noqa: E402
from engine import ROOT, GRAHAS, _FLAGS, _adb_coord  # noqa: E402


def build():
    # People of the Gauquelin database whose marriages were already used for rule M1-MD (training part of experiment 3)
    train = engine.Data("train")
    people, _, _ = train.events("marriage")
    used = {train.ogid_qid[i][0] for i in people}

    # Marriages from Wikidata and Wikipedia for all Gauquelin people with an unambiguous link
    dates = collections.defaultdict(set)   # ogid -> dates
    for part in ("train", "holdout", "new"):
        d = train if part == "train" else engine.Data(part)
        for ogid, qid in d.ogid_qid:
            dates[ogid] |= d._events.get(("marriage", qid), set())

    # Gauquelin charts
    charts = {}
    for name in ("charts.jsonl", "charts_new.jsonl"):
        for line in open(os.path.join(ROOT, "data/interim", name), encoding="utf-8"):
            c = json.loads(line)
            charts.setdefault(c["ogid"], {"jd_ut": c["jd_ut"], "lagna": {"lon": c["lagna"]["lon"]},
                                          "grahas": {g: {"lon": c["grahas"][g]["lon"]} for g in GRAHAS}})

    # People shared with Astro-Databank: marriages from Astro-Databank and the chart by its time when rated AA or A
    pair = {r["ADB_ID"]: r["OGID"] for r in csv.DictReader(
        open(os.path.join(ROOT, "data/interim/adb_ogdb.csv"), encoding="utf-8"), delimiter=";")}
    adb_chart = 0
    for _, e in ET.iterparse(os.path.join(ROOT, engine.ADB_XML)):
        if e.tag != "adb_entry":
            continue
        ogid = pair.get(e.get("adb_id"))
        if ogid:
            for x in e.findall("research_data/events/event"):
                s = x.find("event_data/sbdate")
                if x.get("sevcode") == "Relationship : Marriage" and s is not None and s.get("ccalendar") == "g" \
                        and int(s.get("iday") or 0):
                    try:
                        dates[ogid].add(datetime.date(int(s.get("iyear")), int(s.get("imonth")), int(s.get("iday"))).isoformat())
                    except ValueError:
                        pass
            pub = e.find("public_data")
            t, place = pub.find("bdata/sbtime"), pub.find("bdata/place")
            if pub.findtext("roddenrating") in ("AA", "A") and t is not None and t.get("jd_ut") \
                    and re.match(r"\d\d:\d\d", t.text or "") and place is not None:
                lat, lon, jd = _adb_coord(place.get("slati")), _adb_coord(place.get("slong")), float(t.get("jd_ut"))
                if lat is not None and lon is not None and abs(lat) < 66:
                    g = {n: {"lon": swe.calc_ut(jd, b, _FLAGS)[0][0] % 360} for n, b in zip(GRAHAS[:8], (
                        swe.SUN, swe.MOON, swe.MARS, swe.MERCURY, swe.JUPITER, swe.VENUS, swe.SATURN, swe.TRUE_NODE))}
                    g["Кету"] = {"lon": (g["Раху"]["lon"] + 180) % 360}
                    charts[ogid] = {"jd_ut": jd, "lagna": {"lon": swe.houses_ex(jd, lat, lon, b"W", swe.FLG_SIDEREAL)[1][0]},
                                    "grahas": g}
                    adb_chart += 1
        e.clear()

    ids, rows, events = [], [], {}
    for ogid, dd in dates.items():
        if ogid in used or ogid not in charts or not dd:
            continue
        kept = []   # dates of one marriage from different sources (closer than 60 days) are counted once
        for x in sorted(dd):
            if not kept or (datetime.date.fromisoformat(x) - datetime.date.fromisoformat(kept[-1])).days > 60:
                kept.append(x)
        ids.append(ogid)
        rows.append(charts[ogid])
        events[("marriage", ogid)] = set(kept)
    data = object.__new__(engine.Data)
    data.qids, data.ogid_qid, data._adb_events = ids, [], events
    data._finish(rows, "adb-custom")
    return data, len(used), adb_chart


if __name__ == "__main__":
    d, used, adb_chart = build()
    p, o, a = d.events("marriage")
    print(f"исключено (браки уже в опыте 3): {used}; карт по времени Astro-Databank: {adb_chart}")
    print(f"людей {len(p)}; браков {len(a)}")
