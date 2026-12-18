"""Charts for people who did not take part in experiments 1–5 (independent sample).

Group A: OGDB records with a known universal time but without a Gauquelin or Müller series number.
Group B: French records without universal time; the time is restored from civil time
         (scripts/french_time.py), coordinates are taken at the centre of the department.
Output: data/interim/charts_new.jsonl
"""
import csv
import datetime
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "astro"))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import chart  # noqa: E402
import french_time as ft  # noqa: E402


def main():
    dep = ft.departments()
    old = {}
    for line in open(os.path.join(ROOT, "data/interim/charts.jsonl"), encoding="utf-8"):
        c = json.loads(line)
        old[c["ogid"]] = line
    a = b = 0
    with open(os.path.join(ROOT, "data/interim/charts_new.jsonl"), "w", encoding="utf-8") as out:
        for r in csv.DictReader(open(os.path.join(ROOT, "data/raw/ogdb/ogdb-time.csv"), encoding="utf-8"), delimiter=";"):
            if r["OGID"] in old:
                if not (r["GQID"] or r["MUID"]):
                    out.write(old[r["OGID"]])
                    a += 1
                continue
            code = r["C2"].strip().upper().lstrip("0")
            if r["CY"] != "FR" or r["DATE-UT"] or code not in dep or not re.match(r"\d{4}-\d\d-\d\d \d\d:\d\d(:\d\d)?$", r["DATE"]):
                continue
            try:
                local = datetime.datetime.fromisoformat(r["DATE"])
            except ValueError:
                continue
            if not ft.usable(local, code):
                continue
            lat, lon = dep[code]
            born = ft.to_ut(local, lon)
            c = chart.chart(born, lat, lon)
            c.pop("dasha")
            out.write(json.dumps({"ogid": r["OGID"], "birth_ut": born.isoformat(), "lat": lat, "lon": lon, **c},
                                 ensure_ascii=False) + "\n")
            b += 1
    print(f"группа A: {a}; группа B: {b}")


if __name__ == "__main__":
    main()
