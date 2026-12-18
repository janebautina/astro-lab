"""Loading the remaining files into Supabase: the Wikidata cache, raw extraction responses,
Astro-Databank sample records in their original form, experiment protocols and results."""
import glob
import json
import os
import sys
import time
import urllib.error
import xml.etree.ElementTree as ET

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from load_all import person_ids  # noqa: E402
from load_supabase import ROOT, post  # noqa: E402


def send(table, batch, key):
    """Sending with retry: the connection sometimes drops on large batches."""
    for attempt in range(5):
        try:
            return post(table, batch, key)
        except urllib.error.URLError as e:
            print(f"{table}: сбой соединения ({e.reason}), повтор {attempt + 1}", flush=True)
            time.sleep(10 * (attempt + 1))
    sys.exit(f"{table}: не удалось отправить пакет после 5 попыток")


def chunks(rows, table, key, limit=500_000):
    batch, size, total = [], 0, 0
    for row in rows:
        batch.append(row)
        size += len(json.dumps(row, ensure_ascii=False))
        if size > limit or len(batch) >= 500:
            send(table, batch, key)
            total, batch, size = total + len(batch), [], 0
    if batch:
        send(table, batch, key)
    print(table, total + len(batch))


def main():
    by_key, _ = person_ids()
    rows = {}
    for path in sorted(glob.glob(os.path.join(ROOT, "data/interim/extracted/*.jsonl"))):
        batch = os.path.basename(path)[:-6]
        for line in open(path, encoding="utf-8"):
            r = json.loads(line)
            rows[(batch, r["id"])] = {"batch": batch, "qid": r["id"], "events": r.get("events", [])}
    chunks(rows.values(), "extraction_raw", "batch,qid")

    root = ET.parse(glob.glob(os.path.join(ROOT, "data/raw/adb_sample/unz/*.xml"))[0]).getroot()
    chunks([{"adb_id": e.get("adb_id"), "person_id": by_key.get("adb:" + e.get("adb_id")),
             "entry_xml": ET.tostring(e, encoding="unicode")} for e in root.findall("adb_entry")], "adb_raw", "adb_id")

    files = glob.glob(os.path.join(ROOT, "experiments/**/*.md"), recursive=True) + \
        glob.glob(os.path.join(ROOT, "experiments/**/*.json"), recursive=True) + \
        [os.path.join(ROOT, p) for p in ("data/interim/review_sample.csv", "data/interim/fr_departments.json",
                                         "data/interim/ogdb_wikidata.csv", "CLAUDE.md")]
    chunks([{"path": os.path.relpath(p, ROOT), "body": open(p, encoding="utf-8").read()} for p in files],
           "project_files", "path")


if __name__ == "__main__":
    main()
