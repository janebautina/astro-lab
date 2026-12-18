"""Matching Open Gauquelin Database records to Wikidata by birth date and name.

Input:  data/raw/ogdb/ogdb-time.csv
Output: data/interim/ogdb_wikidata.csv  (OGID; QID; label; number of candidates)
Cache of Wikidata responses: data/interim/wd_by_date.jsonl (the script can be interrupted and restarted).

A match is a Wikidata record with the same birth date whose label contains
the surname and the first given name from OGDB (ignoring case and diacritics).
Records with several candidates are flagged and do not enter experiments without a manual check.
"""
import csv
import json
import os
import re
import sys
import time
import unicodedata
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "data/raw/ogdb/ogdb-time.csv")
OUT_DIR = os.path.join(ROOT, "data/interim")
CACHE = os.path.join(OUT_DIR, "wd_by_date.jsonl")
OUT = os.path.join(OUT_DIR, "ogdb_wikidata.csv")
ENDPOINT = "https://query.wikidata.org/sparql"
UA = "astro-research-script/0.1"
BATCH = 25


def norm(s):
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z ]", " ", s.lower()).split()


def birth_date(r):
    """Birth date: from the document (DATE), and if it is missing, from universal time (DATE-UT)."""
    for col in ("DATE", "DATE-UT"):
        if re.match(r"\d{4}-\d\d-\d\d", r[col]):
            return r[col][:10]
    return ""


def sparql(dates):
    values = " ".join(f'"{d}T00:00:00Z"^^xsd:dateTime' for d in dates)
    query = (
        "SELECT ?p ?d ?l WHERE { VALUES ?d { %s } ?p wdt:P569 ?d ; wdt:P31 wd:Q5 ; rdfs:label ?l . "
        'FILTER(LANG(?l) IN ("en","fr","de","it","nl")) }' % values
    )
    data = urllib.parse.urlencode({"query": query, "format": "json"}).encode()
    req = urllib.request.Request(ENDPOINT, data=data, headers={"User-Agent": UA})
    for attempt in range(5):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.load(r)["results"]["bindings"]
        except Exception as e:  # network error or rate limit: wait and retry
            print("retry", attempt, type(e).__name__, file=sys.stderr, flush=True)
            time.sleep(15 * (attempt + 1))
    return None


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    rows = list(csv.DictReader(open(SRC, encoding="utf-8"), delimiter=";"))
    dates = sorted({birth_date(r) for r in rows} - {""})

    by_date = {}
    if os.path.exists(CACHE):
        for line in open(CACHE, encoding="utf-8"):
            rec = json.loads(line)
            by_date[rec["date"]] = rec["people"]
    todo = [d for d in dates if d not in by_date]
    print(f"dates total {len(dates)}, cached {len(by_date)}, to fetch {len(todo)}", flush=True)

    with open(CACHE, "a", encoding="utf-8") as cache:
        for i in range(0, len(todo), BATCH):
            chunk = todo[i:i + BATCH]
            res = sparql(chunk)
            if res is None:
                print("failed batch", chunk[0], file=sys.stderr, flush=True)
                continue
            got = {d: {} for d in chunk}
            for b in res:
                d = b["d"]["value"][:10]
                qid = b["p"]["value"].rsplit("/", 1)[-1]
                got.setdefault(d, {}).setdefault(qid, []).append(b["l"]["value"])
            for d, people in got.items():
                people = {q: sorted(set(ls)) for q, ls in people.items()}
                by_date[d] = people
                cache.write(json.dumps({"date": d, "people": people}, ensure_ascii=False) + "\n")
            cache.flush()
            if (i // BATCH) % 20 == 0:
                print(f"fetched {i + len(chunk)}/{len(todo)}", flush=True)
            time.sleep(1)

    matched = ambiguous = 0
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["OGID", "QID", "LABEL", "N_CANDIDATES"])
        for r in rows:
            fam, giv = norm(r["FNAME"]), norm(r["GNAME"])
            if not fam:
                continue
            cands = []
            for qid, labels in by_date.get(birth_date(r), {}).items():
                for label in labels:
                    toks = norm(label)
                    if all(t in toks for t in fam) and (not giv or giv[0] in toks):
                        cands.append((qid, label))
                        break
            if len(cands) == 1:
                matched += 1
            elif len(cands) > 1:
                ambiguous += 1
            for qid, label in cands:
                w.writerow([r["OGID"], qid, label, len(cands)])
    print(f"records {len(rows)}; one match {matched}; several {ambiguous}; none {len(rows) - matched - ambiguous}")


if __name__ == "__main__":
    main()
