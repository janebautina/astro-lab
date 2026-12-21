"""Draw a stratified random sample of the Wikipedia events that enter the experiments, for checking by hand.

Only events used in the analyses are eligible: kinds mapped in experiments/engine.py EVENT_TYPES and
year_from_context false. The sample has about the same number of events of each type. For each event the
script finds the supporting quotation in the stored article text and writes the surrounding paragraph, so a
reader can judge the event without opening Wikipedia.

Output (not in git, data/ is ignored): data/interim/extraction_check/sample.csv
Columns to fill in by the checker: date_ok, type_ok, person_ok (yes / no / unclear) and note.
"""
import csv
import glob
import json
import os
import random
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "experiments"))
from engine import BATCH, EVENT_TYPES  # noqa: E402

SEED = 20261221
PER_TYPE = {"death": 17, "marriage": 17, "child_birth": 16, "appointment": 17, "award": 17, "misfortune": 16}
OUT = os.path.join(ROOT, "data/interim/extraction_check")

kind_type = {k: t for t, (wp, _) in EVENT_TYPES.items() for k in wp}
label = {r["QID"]: r["LABEL"] for r in csv.DictReader(
    open(os.path.join(ROOT, "data/interim/ogdb_wikidata.csv"), encoding="utf-8"), delimiter=";")}

pool = {t: [] for t in PER_TYPE}
for line in open(os.path.join(ROOT, f"data/interim/extracted/{BATCH}.jsonl"), encoding="utf-8"):
    rec = json.loads(line)
    for e in rec["events"]:
        if e["kind"] in kind_type and not e["year_from_context"]:
            pool[kind_type[e["kind"]]].append((rec["id"], e))

norm = lambda s: re.sub(r"\s+", " ", re.sub(r"<ref[^>]*?/>|<ref.*?</ref>", "", s, flags=re.S)).lower()  # noqa: E731


def context(qid, quote):
    """Returns (language, paragraph containing the quotation) or ('', '') if not found."""
    q = norm(quote).strip()
    for f in sorted(glob.glob(os.path.join(ROOT, "data/raw/wikipedia", f"{qid}.*.txt"))):
        lang = os.path.basename(f).split(".")[1]
        for para in open(f, encoding="utf-8").read().split("\n\n"):
            text = norm(para)
            if q and q in text:
                k = text.index(q)
                return lang, ("..." if k > 900 else "") + text[max(0, k - 900):k + len(q) + 900] + ("..." if k + len(q) + 900 < len(text) else "")
    return "", ""


rng = random.Random(SEED)
rows = []
for t, n in PER_TYPE.items():
    for qid, e in rng.sample(pool[t], n):
        lang, para = context(qid, e["quote"])
        rows.append({"type": t, "kind": e["kind"], "qid": qid, "person": label.get(qid, ""), "date": e["date"],
                     "description": e["description"], "quote": e["quote"], "article_language": lang,
                     "wikidata": f"https://www.wikidata.org/wiki/{qid}", "paragraph": para,
                     "date_ok": "", "type_ok": "", "person_ok": "", "note": ""})
rng.shuffle(rows)
os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, "sample.csv"), "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["no"] + list(rows[0]))
    w.writeheader()
    for i, r in enumerate(rows, 1):
        w.writerow({"no": i, **r})
print("eligible events by type:", {t: len(v) for t, v in pool.items()})
print(f"sample: {len(rows)} events; paragraph found for {sum(1 for r in rows if r['paragraph'])}")
