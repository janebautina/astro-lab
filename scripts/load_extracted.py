"""Загрузка в Supabase событий, извлечённых из Википедии (scripts/extract_events.py).

Запуск: python scripts/load_extracted.py data/interim/extracted/<пакет>.jsonl
Повторный запуск безопасен: событие определяется человеком, видом, датой и хэшем цитаты.
"""
import datetime
import hashlib
import json
import os
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from load_supabase import BASE, KEY, post  # noqa: E402


def person_ids():
    ids, offset = {}, 0
    while True:
        req = urllib.request.Request(
            f"{BASE}persons?select=id,wikidata_qid&wikidata_qid=not.is.null&order=id&limit=1000&offset={offset}",
            headers={"apikey": KEY, "Authorization": "Bearer " + KEY})
        page = json.load(urllib.request.urlopen(req, timeout=120))
        ids.update({p["wikidata_qid"]: p["id"] for p in page})
        if len(page) < 1000:
            return ids
        offset += 1000


def main(path):
    post("sources", [{"id": "wikipedia", "url": "https://www.wikipedia.org", "license": "CC BY-SA 4.0",
                      "terms_read_on": "2026-12-16",
                      "notes": "События извлечены из текстов статей моделью claude-opus-5-5; " + os.path.basename(path)}], "id")
    ids = person_ids()
    rows, seen, no_person = [], set(), 0
    for line in open(path, encoding="utf-8"):
        rec = json.loads(line)
        pid = ids.get(rec["id"])
        if pid is None:
            no_person += len(rec["events"])
            continue
        for e in rec["events"]:
            datetime.date.fromisoformat(e["date"])
            ref = hashlib.sha256(e["quote"].encode()).hexdigest()[:16]
            key = (pid, e["kind"], e["date"], ref)
            if key in seen:
                continue
            seen.add(key)
            rows.append({"person_id": pid, "source_id": "wikipedia", "source_ref": ref, "category": e["category"],
                         "kind": e["kind"], "event_date": e["date"], "date_precision": "day",
                         "details": {"description": e["description"], "quote": e["quote"],
                                     "year_from_context": e["year_from_context"]}})
    post("events", rows, "person_id,source_id,kind,event_date,source_ref")
    print(f"загружено событий {len(rows)}; пропущено событий людей без однозначной связи с Wikidata: {no_person}")


if __name__ == "__main__":
    main(sys.argv[1])
