"""Loading into Supabase everything that was stored only in files: the whole Gauquelin database,
computed charts, Wikidata cards, Wikipedia texts, all checks of experiment 5.
Tables: db/storage.sql. Re-running is safe.

Run:  python scripts/load_all.py [ogdb] [charts] [cards] [scan] [wikipedia]
"""
import csv
import json
import os
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from load_supabase import BASE, KEY, ROOT, post  # noqa: E402

GRAHAS = ["Солнце", "Луна", "Марс", "Меркурий", "Юпитер", "Венера", "Сатурн", "Раху", "Кету"]


def person_ids():
    by_key, by_qid, start = {}, {}, 0
    while True:
        req = urllib.request.Request(f"{BASE}persons?select=id,ext_key,wikidata_qid&order=id&offset={start}&limit=1000",
                                     headers={"apikey": KEY, "Authorization": "Bearer " + KEY})
        rows = json.loads(urllib.request.urlopen(req, timeout=120).read())
        for r in rows:
            by_key[r["ext_key"]] = r["id"]
            if r["wikidata_qid"]:
                by_qid[r["wikidata_qid"]] = r["id"]
        if len(rows) < 1000:
            return by_key, by_qid
        start += 1000


def main():
    what = set(sys.argv[1:]) or {"ogdb", "charts", "cards", "scan", "wikipedia"}
    by_key, by_qid = person_ids()

    if "ogdb" in what:
        match = {}
        for m in csv.DictReader(open(os.path.join(ROOT, "data/interim/ogdb_wikidata.csv"), encoding="utf-8"), delimiter=";"):
            match[m["OGID"]] = (m["QID"] or None, int(m["N_CANDIDATES"] or 0))
        rows, seen = [], set()
        for r in csv.DictReader(open(os.path.join(ROOT, "data/raw/ogdb/ogdb-time.csv"), encoding="utf-8"), delimiter=";"):
            if not r["OGID"] or r["OGID"] in seen:
                continue
            seen.add(r["OGID"])
            qid, n = match.get(r["OGID"], (None, None))
            rows.append({"ogid": r["OGID"], "occu": r["OCCU"], "gqid": r["GQID"], "muid": r["MUID"], "fname": r["FNAME"],
                         "gname": r["GNAME"], "date_local": r["DATE"], "tzo": r["TZO"], "date_ut": r["DATE-UT"],
                         "place": r["PLACE"], "c1": r["C1"], "c2": r["C2"], "c3": r["C3"], "cy": r["CY"], "lg": r["LG"],
                         "lat": r["LAT"], "geoid": r["GEOID"], "person_id": by_key.get("ogdb:" + r["OGID"]),
                         "wikidata_qid": qid, "wikidata_candidates": n})
        post("ogdb_raw", rows, "ogid")
        print("ogdb_raw", len(rows))

    if "charts" in what:
        rows = {}
        for name, basis in (("charts.jsonl", "ogdb-ut"), ("charts_new.jsonl", "ogdb-restored")):
            for line in open(os.path.join(ROOT, "data/interim", name), encoding="utf-8"):
                c = json.loads(line)
                pid = by_key.get("ogdb:" + c["ogid"])
                if pid is None or pid in rows:
                    continue
                rows[pid] = {"person_id": pid, "time_basis": basis, "birth_ut": c["birth_ut"], "jd_ut": c["jd_ut"],
                             "lat": c["lat"], "lon": c["lon"], "ayanamsa": c.get("ayanamsa"), "lagna_lon": c["lagna"]["lon"],
                             "graha_lon": [c["grahas"][g]["lon"] for g in GRAHAS],
                             "graha_retrograde": [c["grahas"][g]["retrograde"] for g in GRAHAS]}
        post("charts", list(rows.values()), "person_id")
        print("charts", len(rows))

    if "cards" in what:
        rows = [{"qid": c["qid"], "person_id": by_qid.get(c["qid"]), "card": c}
                for c in map(json.loads, open(os.path.join(ROOT, "data/interim/persons.jsonl"), encoding="utf-8"))]
        post("wikidata_cards", rows, "qid")
        print("wikidata_cards", len(rows))

    if "scan" in what:
        rows = json.load(open(os.path.join(ROOT, "experiments/2026-12-17_pattern_scan/train_all.json"), encoding="utf-8"))
        post("pattern_scan_results", [{k: r[k] for k in ("event", "feature", "people", "events", "observed", "expected", "z")}
                                      for r in rows], "event,feature")
        print("pattern_scan_results", len(rows))

    if "wikipedia" in what:
        folder = os.path.join(ROOT, "data/raw/wikipedia")
        batch, size, total = [], 0, 0
        for name in sorted(os.listdir(folder)):
            qid, lang, _ = name.split(".")
            body = open(os.path.join(folder, name), encoding="utf-8", errors="replace").read().replace("\x00", "")
            batch.append({"qid": qid, "lang": lang, "person_id": by_qid.get(qid), "body": body})
            size += len(body)
            if size > 3_000_000 or len(batch) >= 200:
                post("wikipedia_texts", batch, "qid,lang")
                total += len(batch)
                batch, size = [], 0
        if batch:
            post("wikipedia_texts", batch, "qid,lang")
            total += len(batch)
        print("wikipedia_texts", total)


if __name__ == "__main__":
    main()
