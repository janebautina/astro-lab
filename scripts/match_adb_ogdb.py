"""Finding the same people in Astro-Databank and the Gauquelin database.

A match (ignoring diacritics and case), given the same birth date:
  A. same surname and same first given name;
  B. same surname and either the given names start the same way (3 letters or more) or the local time matches;
  C. the local time matches and the names share a word of 4 letters or more.
Only one-to-one pairs are kept. Output: data/interim/adb_ogdb.csv
"""
import collections
import csv
import datetime
import os
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET

import swisseph as swe

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def norm(text):
    text = unicodedata.normalize("NFKD", text or "").encode("ascii", "ignore").decode().lower()
    return re.findall(r"[a-z]+", text)


def main():
    ogdb = collections.defaultdict(list)   # (date, surname, given name) -> records
    for r in csv.DictReader(open(os.path.join(ROOT, "data/raw/ogdb/ogdb-time.csv"), encoding="utf-8"), delimiter=";"):
        date = (r["DATE"] or r["DATE-UT"])[:10]
        fam, giv = norm(r["FNAME"]), norm(r["GNAME"])
        if date and (fam or giv):
            time = (r["DATE"][11:16] if len(r["DATE"]) >= 16 else "")
            ogdb[date].append((r["OGID"], time, "".join(fam), giv, set(fam + giv)))

    pairs = []
    for _, e in ET.iterparse(sys.argv[1]):
        if e.tag != "adb_entry":
            continue
        pub = e.find("public_data")
        d = pub.find("bdata/sbdate") if pub.find("bdata") is not None else None
        if pub.find("datatype").get("sdatatype") == "Public Figure" and d is not None:
            y, m, dd = (int(d.get(k) or 0) for k in ("iyear", "imonth", "iday"))
            try:
                if d.get("ccalendar") == "j":
                    y, m, dd, _ = swe.revjul(swe.julday(y, m, dd, 12.0, swe.JUL_CAL), swe.GREG_CAL)
                date = datetime.date(y, m, dd).isoformat()
            except ValueError:
                date = None
            name = pub.findtext("name") or ""
            fam, _, giv = name.partition(",")
            fam, giv = norm(fam), norm(giv)
            if date and (fam or giv):
                t = pub.find("bdata/sbtime")
                mine = (t.text or "")[:5] if t is not None else ""
                tokens = {w for w in fam + giv if len(w) >= 4}
                for ogid, time, ofam, ogiv, otokens in ogdb.get(date, []):
                    same_time = bool(mine) and mine == time
                    same_fam = bool(fam) and "".join(fam) == ofam
                    g1, g2 = (giv[0] if giv else ""), (ogiv[0] if ogiv else "")
                    prefix = len(g1) >= 3 and len(g2) >= 3 and (g1.startswith(g2) or g2.startswith(g1))
                    rule = "A" if same_fam and g1 and g1 == g2 else "B" if same_fam and (prefix or same_time) else \
                        "C" if same_time and tokens & otokens else None
                    if rule:
                        pairs.append((e.get("adb_id"), ogid, mine, time, rule))
        e.clear()

    a_count = collections.Counter(p[0] for p in pairs)
    o_count = collections.Counter(p[1] for p in pairs)
    good = [p for p in pairs if a_count[p[0]] == 1 and o_count[p[1]] == 1]
    with open(os.path.join(ROOT, "data/interim/adb_ogdb.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["ADB_ID", "OGID", "ADB_TIME", "OGDB_TIME", "RULE"])
        w.writerows(good)
    both = [p for p in good if p[2] and p[3]]
    same = sum(p[2] == p[3] for p in both)
    print("по правилам:", dict(collections.Counter(p[4] for p in good)))
    print(f"пар всего {len(pairs)}; однозначных {len(good)}; у обеих есть местное время {len(both)}; время совпало {same}")


if __name__ == "__main__":
    main()
