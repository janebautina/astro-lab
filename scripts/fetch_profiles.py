"""Collecting information about people found in OGDB: the Wikidata card and Wikipedia article texts.

Input:  data/interim/ogdb_wikidata.csv (unambiguous matches only)
Output: data/interim/persons.jsonl          card: names, sex, citizenship, occupations, article links
        data/raw/wikipedia/<QID>.<lang>.txt  article text in wiki markup (CC BY-SA, not committed to git)
The script can be interrupted and restarted: finished items are skipped.
"""
import csv
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "data/interim/ogdb_wikidata.csv")
PERSONS = os.path.join(ROOT, "data/interim/persons.jsonl")
WIKI_DIR = os.path.join(ROOT, "data/raw/wikipedia")
UA = "astro-research-script/0.1"
LANGS = ["en", "fr", "de", "it", "nl", "ru", "es"]
CLAIMS = {"P21": "sex", "P27": "citizenship", "P106": "occupation", "P19": "birth_place", "P20": "death_place"}
MAX_ARTICLES = 2  # the one expected to be longest: the language of the country, then English


def get(url, params):
    req = urllib.request.Request(url, data=urllib.parse.urlencode(params).encode(), headers={"User-Agent": UA})
    for attempt in range(8):
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            # 429 = too many requests: wait as long as the server asks
            wait = int(e.headers.get("Retry-After") or 30) + 5 if e.code == 429 else 20 * (attempt + 1)
            print("http", e.code, "wait", wait, file=sys.stderr, flush=True)
            time.sleep(wait)
        except Exception as e:
            print("retry", attempt, type(e).__name__, file=sys.stderr, flush=True)
            time.sleep(10 * (attempt + 1))
    return None


def fetch_cards(qids):
    done = set()
    if os.path.exists(PERSONS):
        done = {json.loads(line)["qid"] for line in open(PERSONS, encoding="utf-8")}
    todo = [q for q in qids if q not in done]
    print(f"cards: have {len(done)}, to fetch {len(todo)}", flush=True)
    with open(PERSONS, "a", encoding="utf-8") as out:
        for i in range(0, len(todo), 50):
            data = get("https://www.wikidata.org/w/api.php", {
                "action": "wbgetentities", "ids": "|".join(todo[i:i + 50]), "format": "json",
                "props": "labels|claims|sitelinks", "languages": "|".join(LANGS),
                "sitefilter": "|".join(l + "wiki" for l in LANGS),
            })
            if data is None:
                print("failed cards", i, file=sys.stderr, flush=True)
                continue
            for qid, ent in data.get("entities", {}).items():
                card = {"qid": qid,
                        "labels": {l: v["value"] for l, v in ent.get("labels", {}).items()},
                        "sitelinks": {k[:-4]: v["title"] for k, v in ent.get("sitelinks", {}).items()}}
                for prop, name in CLAIMS.items():
                    vals = []
                    for c in ent.get("claims", {}).get(prop, []):
                        v = c.get("mainsnak", {}).get("datavalue", {}).get("value", {})
                        if isinstance(v, dict) and "id" in v:
                            vals.append(v["id"])
                    card[name] = vals
                out.write(json.dumps(card, ensure_ascii=False) + "\n")
            out.flush()
            time.sleep(0.3)


def fetch_articles(country_by_qid):
    """Article texts in wiki markup, 50 articles per request, so as not to overload Wikipedia."""
    os.makedirs(WIKI_DIR, exist_ok=True)
    native = {"FR": "fr", "BE": "fr", "IT": "it", "DE": "de", "NL": "nl", "US": "en", "GB": "en",
              "CH": "de", "AT": "de", "ES": "es", "RU": "ru", "DZ": "fr"}
    wanted = {}  # lang -> {title: qid}
    for line in open(PERSONS, encoding="utf-8"):
        card = json.loads(line)
        order = [native.get(country_by_qid.get(card["qid"], ""), "en"), "en"] + LANGS
        for lang in [l for l in dict.fromkeys(order) if l in card["sitelinks"]][:MAX_ARTICLES]:
            if not os.path.exists(os.path.join(WIKI_DIR, f"{card['qid']}.{lang}.txt")):
                wanted.setdefault(lang, {})[card["sitelinks"][lang]] = card["qid"]
    saved = 0
    for lang, titles in wanted.items():
        names = sorted(titles)
        print(f"articles {lang}: to fetch {len(names)}", flush=True)
        for i in range(0, len(names), 50):
            data = get(f"https://{lang}.wikipedia.org/w/api.php", {
                "action": "query", "prop": "revisions", "rvprop": "content", "rvslots": "main",
                "titles": "|".join(names[i:i + 50]), "format": "json", "formatversion": 2, "redirects": 1,
            })
            if data is None:
                print("failed", lang, i, file=sys.stderr, flush=True)
                continue
            q = data.get("query", {})
            back = {}  # final title -> requested title
            for step in ("normalized", "redirects"):
                for m in q.get(step, []):
                    back[m["to"]] = back.pop(m["from"], m["from"])
            for page in q.get("pages", []):
                asked = back.get(page.get("title"), page.get("title"))
                revs = page.get("revisions") or []
                if asked in titles and revs:
                    with open(os.path.join(WIKI_DIR, f"{titles[asked]}.{lang}.txt"), "w", encoding="utf-8") as f:
                        f.write(revs[0]["slots"]["main"]["content"])
                    saved += 1
            if (i // 50) % 20 == 0:
                print(f"articles {lang}: {i + 50}/{len(names)}, saved {saved}", flush=True)
            time.sleep(3)
    print("articles saved", saved)


def main():
    rows = [r for r in csv.DictReader(open(SRC, encoding="utf-8"), delimiter=";") if r["N_CANDIDATES"] == "1"]
    qids = sorted({r["QID"] for r in rows})
    ogdb = {r["OGID"]: r["CY"] for r in csv.DictReader(
        open(os.path.join(ROOT, "data/raw/ogdb/ogdb-time.csv"), encoding="utf-8"), delimiter=";")}
    country_by_qid = {r["QID"]: ogdb.get(r["OGID"], "") for r in rows}
    fetch_cards(qids)
    fetch_articles(country_by_qid)


if __name__ == "__main__":
    main()
