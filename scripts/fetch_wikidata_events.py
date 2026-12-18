"""Dated life events for all Wikidata humans with a day-precise Gregorian birth date, born 1800-2005.

    python scripts/fetch_wikidata_events.py death|marriage|child [first_year last_year]

death:    date of death (P570), precision year or finer
marriage: start time (P580) of a spouse statement (P26)
child:    date of birth (P569) of a child (P40)
One query per birth year (per month if the year is too large). Output: data/raw/wikidata_<kind>/<year>.tsv
with columns person, birth, event date, precision, [other person], English label.
Wikidata content is CC0. No outcome is computed here."""
import os
import sys
import time
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HEAD = '''?bv wikibase:timeValue ?b . FILTER(?b >= "%s-01T00:00:00Z"^^xsd:dateTime && ?b < "%s-01T00:00:00Z"^^xsd:dateTime)
 ?bv wikibase:timePrecision 11 ; wikibase:timeCalendarModel wd:Q1985727 . ?p p:P569/psv:P569 ?bv ; wdt:P31 wd:Q5 . '''
LABEL = ' OPTIONAL { ?p rdfs:label ?l FILTER(lang(?l) = "en") } }'
QUERY = {
    "death": "SELECT ?p ?b ?t ?tp ?l WHERE { " + HEAD +
             "?p p:P570/psv:P570 ?v . ?v wikibase:timeValue ?t ; wikibase:timePrecision ?tp . FILTER(?tp >= 9)" + LABEL,
    "marriage": "SELECT ?p ?b ?t ?tp ?o ?l WHERE { " + HEAD +
                "?p p:P26 ?s . ?s ps:P26 ?o ; pqv:P580 ?v . ?v wikibase:timeValue ?t ; wikibase:timePrecision ?tp ." + LABEL,
    "child": "SELECT ?p ?b ?t ?tp ?o ?l WHERE { " + HEAD +
             "?p wdt:P40 ?o . ?o p:P569/psv:P569 ?v . ?v wikibase:timeValue ?t ; wikibase:timePrecision ?tp ." + LABEL,
}


def fetch(kind, start, end):
    data = urllib.parse.urlencode({"query": QUERY[kind] % (start, end)}).encode()
    req = urllib.request.Request("https://query.wikidata.org/sparql", data=data,
                                 headers={"User-Agent": "astro-research-script/0.1", "Accept": "text/tab-separated-values"})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                body = r.read().decode()
            if "TimeoutException" not in body and body.endswith("\n"):
                return body
        except Exception as e:
            print("retry", start, type(e).__name__, flush=True)
        time.sleep(20 * (attempt + 1))
    return None


def main():
    kind = sys.argv[1]
    first, last = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (1800, 2005)
    out = os.path.join(ROOT, "data/raw/wikidata_" + kind)
    os.makedirs(out, exist_ok=True)
    for year in range(first, last + 1):
        path = os.path.join(out, f"{year}.tsv")
        if os.path.exists(path):
            continue
        body = fetch(kind, f"{year}-01", f"{year + 1}-01")
        if body is None:                                    # year too large for one query: by month
            parts = [fetch(kind, f"{year}-{m:02d}", f"{year}-{m + 1:02d}" if m < 12 else f"{year + 1}-01") for m in range(1, 13)]
            if any(x is None for x in parts):
                print("FAILED", year, flush=True)
                continue
            body = parts[0] + "".join(x.split("\n", 1)[1] for x in parts[1:])
        open(path + ".part", "w", encoding="utf-8").write(body)
        os.replace(path + ".part", path)
        print(year, body.count("\n") - 1, flush=True)
        time.sleep(2)


if __name__ == "__main__":
    main()
