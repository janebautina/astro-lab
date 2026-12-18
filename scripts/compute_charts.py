"""Chart calculation for OGDB records with a known universal time and reliable coordinates.

Input:  data/raw/ogdb/ogdb-time.csv (column DATE-UT)
Output: data/interim/charts.jsonl, one line per person: lagna, grahas, navamsha, mahadashas and antardashas.
Records without universal time, without coordinates or with suspect coordinates are skipped.
"""
import csv
import datetime
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "astro"))
import chart  # noqa: E402

SRC = os.path.join(ROOT, "data/raw/ogdb/ogdb-time.csv")
OUT = os.path.join(ROOT, "data/interim/charts.jsonl")


def main():
    done = skipped_time = skipped_place = 0
    with open(OUT, "w", encoding="utf-8") as out:
        for r in csv.DictReader(open(SRC, encoding="utf-8"), delimiter=";"):
            m = re.match(r"(\d{4})-(\d\d)-(\d\d) (\d\d):(\d\d)(?::(\d\d))?$", r["DATE-UT"])
            try:
                born = datetime.datetime(*(int(x or 0) for x in m.groups()))
            except (AttributeError, ValueError):
                skipped_time += 1
                continue
            try:
                lat, lon = float(r["LAT"]), float(r["LG"])
            except ValueError:
                skipped_place += 1
                continue
            suspect = abs(lon) > 180 or abs(lat) > 90 or (r["CY"] == "FR" and r["PLACE"].upper() == "PARIS" and lon < 0)
            if suspect:
                skipped_place += 1
                continue
            c = chart.chart(born, lat, lon)
            c["dasha"] = [[lvl, lord, s.strftime("%Y-%m-%d"), e.strftime("%Y-%m-%d")] for lvl, lord, s, e in c["dasha"]]
            out.write(json.dumps({"ogid": r["OGID"], "birth_ut": born.isoformat(), "lat": lat, "lon": lon, **c},
                                 ensure_ascii=False) + "\n")
            done += 1
    print(f"карт посчитано {done}; нет всемирного времени {skipped_time}; нет или сомнительные координаты {skipped_place}")


if __name__ == "__main__":
    main()
