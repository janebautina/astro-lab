"""Awards with a date (P166 with qualifier P585) for all Wikidata humans with a day-precise Gregorian birth date.
One query per birth year. Output: data/raw/wikidata_awards/<year>.tsv (person, birth, award date, precision, award).
Wikidata content is CC0. No outcome is computed here."""
import os
import sys
import time
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data/raw/wikidata_awards")
Q = '''SELECT ?p ?b ?t ?tp ?a WHERE {
 ?bv wikibase:timeValue ?b . FILTER(?b >= "%s-01T00:00:00Z"^^xsd:dateTime && ?b < "%s-01T00:00:00Z"^^xsd:dateTime)
 ?bv wikibase:timePrecision 11 ; wikibase:timeCalendarModel wd:Q1985727 .
 ?p p:P569/psv:P569 ?bv ; wdt:P31 wd:Q5 ; p:P166 ?s . ?s ps:P166 ?a ; pqv:P585 ?v . ?v wikibase:timeValue ?t ; wikibase:timePrecision ?tp . }'''


def fetch(start, end):
    data = urllib.parse.urlencode({"query": Q % (start, end)}).encode()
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
    os.makedirs(OUT, exist_ok=True)
    for year in range(1800, 2006):
        path = os.path.join(OUT, f"{year}.tsv")
        if os.path.exists(path):
            continue
        body = fetch(f"{year}-01", f"{year + 1}-01")
        if body is None:                                    # year too large for one query: by month
            parts = [fetch(f"{year}-{m:02d}", f"{year}-{m + 1:02d}" if m < 12 else f"{year + 1}-01") for m in range(1, 13)]
            if any(x is None for x in parts):
                print("FAILED", year, flush=True)
                continue
            body = parts[0] + "".join(x.split("\n", 1)[1] for x in parts[1:])
        open(path, "w", encoding="utf-8").write(body)
        print(year, body.count("\n") - 1, flush=True)
        time.sleep(2)


if __name__ == "__main__":
    sys.exit(main())
