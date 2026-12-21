"""Build the public deposit for experiment 22 in data/deposit/ (not in git).

For people who may be alive (born in 1926 or later, no death date in Wikidata or in the
extracted Wikipedia events), events about illness and misfortune are removed from the
extracted Wikipedia events file. Everything else is copied unchanged.
Writes a list of removed records (counts only) and SHA-256 checksums.
"""
import collections
import csv
import hashlib
import json
import os
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BATCH = "msgbatch_01CreoGqKbT1Gja4KHyBVFgB"
OUT = os.path.join(ROOT, "data/deposit")
LAST_SAFE_BIRTH_YEAR = 1925
SENSITIVE_CATEGORIES = {"health", "misfortune"}
SENSITIVE_KINDS = {"arrest", "conviction", "imprisonment", "accident", "injury", "attack"}

ogdb_year = {r["OGID"]: int((r["DATE"] or r["DATE-UT"])[:4]) for r in csv.DictReader(
    open(os.path.join(ROOT, "data/raw/ogdb/ogdb-time.csv"), encoding="utf-8"), delimiter=";")}
birth_year = {}
for r in csv.DictReader(open(os.path.join(ROOT, "data/interim/ogdb_wikidata.csv"), encoding="utf-8"), delimiter=";"):
    birth_year[r["QID"]] = ogdb_year[r["OGID"]]

dead = set()
for r in csv.DictReader(open(os.path.join(ROOT, "data/interim/events.csv"), encoding="utf-8"), delimiter=";"):
    if r["KIND"] == "death":
        dead.add(r["QID"])
records = [json.loads(line) for line in open(os.path.join(ROOT, f"data/interim/extracted/{BATCH}.jsonl"), encoding="utf-8")]
for rec in records:
    if any(e["kind"] == "death" or e["category"] == "death" for e in rec["events"]):
        dead.add(rec["id"])


def maybe_alive(qid):
    year = birth_year.get(qid)
    return qid not in dead and (year is None or year > LAST_SAFE_BIRTH_YEAR)


os.makedirs(OUT, exist_ok=True)
removed = collections.Counter()
people_alive = people_touched = 0
with open(os.path.join(OUT, f"{BATCH}.filtered.jsonl"), "w", encoding="utf-8") as f:
    for rec in records:
        if maybe_alive(rec["id"]):
            people_alive += 1
            keep = [e for e in rec["events"] if e["category"] not in SENSITIVE_CATEGORIES and e["kind"] not in SENSITIVE_KINDS]
            for e in rec["events"]:
                if e not in keep:
                    removed[e["category"]] += 1
            people_touched += len(keep) < len(rec["events"])
            rec = dict(rec, events=keep)
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")

for name in ("events.csv", "ogdb_wikidata.csv"):
    shutil.copy(os.path.join(ROOT, "data/interim", name), os.path.join(OUT, name))

print(f"people in extracted file: {len(records)}")
print(f"people who may be alive: {people_alive}; with removed events: {people_touched}")
print("removed events by category:", dict(removed), "total", sum(removed.values()))

with open(os.path.join(OUT, "SHA256SUMS"), "w") as f:
    for name in sorted(os.listdir(OUT)):
        if name != "SHA256SUMS" and os.path.isfile(os.path.join(OUT, name)):
            f.write(f"{hashlib.sha256(open(os.path.join(OUT, name), 'rb').read()).hexdigest()}  {name}\n")
print(open(os.path.join(OUT, "SHA256SUMS")).read())
