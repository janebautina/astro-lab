"""Загрузка датированных событий из Wikidata для людей, однозначно найденных в OGDB.

Вход:  data/interim/ogdb_wikidata.csv (берутся только строки с одним кандидатом)
Выход: data/interim/events.csv  (QID; kind; date; precision; ref; extra)
Точность: 11 = день, 10 = месяц, 9 = год (как в Wikidata).
"""
import csv
import json
import os
import sys
import time
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "data/interim/ogdb_wikidata.csv")
OUT = os.path.join(ROOT, "data/interim/events.csv")
ENDPOINT = "https://query.wikidata.org/sparql"
UA = "astro-research-script/0.1"
BATCH = 200

# kind -> тело запроса; обязаны вернуть ?p ?t ?prec, по желанию ?ref ?extra
QUERIES = {
    "marriage": "?p p:P26 ?s . ?s ps:P26 ?ref ; pqv:P580 ?v .",
    "marriage_end": "?p p:P26 ?s . ?s ps:P26 ?ref ; pqv:P582 ?v . OPTIONAL { ?s pq:P1534 ?extra }",
    "child_birth": "?p wdt:P40 ?ref . ?ref p:P569/psv:P569 ?v .",
    "position_start": "?p p:P39 ?s . ?s ps:P39 ?ref ; pqv:P580 ?v .",
    "award": "?p p:P166 ?s . ?s ps:P166 ?ref ; pqv:P585 ?v .",
    "significant_event": "?p p:P793 ?s . ?s ps:P793 ?ref ; pqv:P585 ?v .",
    "death": "?p p:P570/psv:P570 ?v . OPTIONAL { ?p wdt:P1196 ?extra }",
}


def sparql(query):
    data = urllib.parse.urlencode({"query": query, "format": "json"}).encode()
    req = urllib.request.Request(ENDPOINT, data=data, headers={"User-Agent": UA})
    for attempt in range(5):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.load(r)["results"]["bindings"]
        except Exception as e:
            print("retry", attempt, type(e).__name__, file=sys.stderr, flush=True)
            time.sleep(15 * (attempt + 1))
    return None


def tail(b, key):
    return b[key]["value"].rsplit("/", 1)[-1] if key in b else ""


def main():
    qids = sorted({r["QID"] for r in csv.DictReader(open(SRC, encoding="utf-8"), delimiter=";")
                   if r["N_CANDIDATES"] == "1"})
    print("people", len(qids), flush=True)
    seen = set()
    failed = 0
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["QID", "KIND", "DATE", "PRECISION", "REF", "EXTRA"])
        for i in range(0, len(qids), BATCH):
            values = " ".join("wd:" + q for q in qids[i:i + BATCH])
            for kind, body in QUERIES.items():
                res = sparql(
                    "SELECT ?p ?t ?prec ?ref ?extra WHERE { VALUES ?p { %s } %s "
                    "?v wikibase:timeValue ?t ; wikibase:timePrecision ?prec . }" % (values, body)
                )
                if res is None:
                    failed += 1
                    print("failed", kind, i, file=sys.stderr, flush=True)
                    continue
                for b in res:
                    row = (tail(b, "p"), kind, b["t"]["value"][:10], b["prec"]["value"],
                           tail(b, "ref"), tail(b, "extra"))
                    if row not in seen:
                        seen.add(row)
                        w.writerow(row)
                time.sleep(0.5)
            print(f"done {min(i + BATCH, len(qids))}/{len(qids)}", flush=True)
    print("rows", len(seen), "failed queries", failed)


if __name__ == "__main__":
    main()
