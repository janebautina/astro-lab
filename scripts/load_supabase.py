"""Загрузка собранных данных в Supabase (проект astro-lab).

Читает ключи из .env. Загружает: источники, людей и данные рождения из OGDB,
события из Wikidata. Повторный запуск безопасен: строки обновляются по уникальным ключам.

Деление на части: 30 % людей попадают в отложенную часть ('holdout') по хэшу ключа записи.
Оно зависит только от ключа, поэтому при повторной загрузке не меняется.
"""
import csv
import datetime
import hashlib
import json
import os
import re
import sys
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENV = dict(line.strip().split("=", 1) for line in open(os.path.join(ROOT, ".env")) if "=" in line)
BASE = ENV["SUPABASE_URL"] + "/rest/v1/"
KEY = ENV["SUPABASE_SERVICE_KEY"]
HOLDOUT_PERCENT = 30
SEX = {"Q6581097": "M", "Q6581072": "F"}
CATEGORY = {"marriage": "love", "marriage_end": "love", "divorce": "love", "child_birth": "children",
            "position_start": "career", "award": "career", "significant_event": "other", "death": "death"}
PRECISION = {"11": "day", "10": "month", "9": "year"}


def post(table, rows, on_conflict, returning=False):
    out = []
    for i in range(0, len(rows), 500):
        req = urllib.request.Request(
            f"{BASE}{table}?on_conflict={on_conflict}", data=json.dumps(rows[i:i + 500]).encode(),
            headers={"apikey": KEY, "Authorization": "Bearer " + KEY, "Content-Type": "application/json",
                     "Prefer": "resolution=merge-duplicates,return=" + ("representation" if returning else "minimal")})
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                body = r.read()
        except urllib.error.HTTPError as e:
            sys.exit(f"{table}: HTTP {e.code} {e.read()[:400].decode(errors='replace')}")
        if returning:
            out.extend(json.loads(body))
    return out


def read(path, **kw):
    return list(csv.DictReader(open(os.path.join(ROOT, path), encoding="utf-8"), delimiter=";", **kw))


def split_of(key):
    return "holdout" if int(hashlib.sha256(key.encode()).hexdigest(), 16) % 100 < HOLDOUT_PERCENT else "train"


def parse_moment(text):
    m = re.match(r"(\d{4}-\d\d-\d\d)(?: (\d\d)[:,.](\d\d)(?::(\d\d))?)?", text)
    if not m:
        return None, None
    try:  # в источнике встречаются невозможные даты вроде 1893-12-47
        datetime.date.fromisoformat(m[1])
    except ValueError:
        return None, None
    # Время вне суток (например, 24:35) в источнике встречается: считаем его неизвестным.
    valid = m[2] and int(m[2]) < 24 and int(m[3]) < 60 and int(m[4] or 0) < 60
    time = f"{m[2]}:{m[3]}:{m[4] or '00'}" if valid else None
    return m[1], time


def parse_tzo(text):
    m = re.match(r"([+-])(\d\d):(\d\d)", text)
    return (1 if m[1] == "+" else -1) * (int(m[2]) * 60 + int(m[3])) if m else None


def main():
    post("sources", [
        {"id": "ogdb", "url": "https://opengauquelin.org", "license": "GPL / FDL / CC-BY-SA-4.0",
         "terms_read_on": "2026-12-16", "notes": "Open Gauquelin Database, файл ogdb-time.csv"},
        {"id": "wikidata", "url": "https://www.wikidata.org", "license": "CC0",
         "terms_read_on": "2026-12-16", "notes": "События и карточки людей"},
    ], "id")

    ogdb = read("data/raw/ogdb/ogdb-time.csv")
    matches = [m for m in read("data/interim/ogdb_wikidata.csv") if m["N_CANDIDATES"] == "1"]
    qid_uses = {}
    for m in matches:
        qid_uses[m["QID"]] = qid_uses.get(m["QID"], 0) + 1
    # QID, доставшийся нескольким записям OGDB, не присваиваем никому: связь ненадёжна.
    qid_of = {m["OGID"]: m["QID"] for m in matches if qid_uses[m["QID"]] == 1}

    cards = {}
    path = os.path.join(ROOT, "data/interim/persons.jsonl")
    if os.path.exists(path):
        cards = {c["qid"]: c for c in map(json.loads, open(path, encoding="utf-8"))}

    events = read("data/interim/events.csv") if os.path.exists(os.path.join(ROOT, "data/interim/events.csv")) else []
    deaths = {}
    for e in events:
        if e["KIND"] == "death" and e["PRECISION"] == "11":
            deaths.setdefault(e["QID"], set()).add(e["DATE"])

    persons, births, seen = [], [], set()
    for r in ogdb:
        key = "ogdb:" + r["OGID"]
        if not r["OGID"] or key in seen:
            continue
        date, time = parse_moment(r["DATE"])
        is_ut = False
        if not date:
            date, time = parse_moment(r["DATE-UT"])
            is_ut = True
        if not date:
            continue
        seen.add(key)
        qid = qid_of.get(r["OGID"])
        card = cards.get(qid, {})
        dd = deaths.get(qid, set())
        persons.append({
            "ext_key": key, "wikidata_qid": qid, "name": f"{r['GNAME']} {r['FNAME']}".strip() or r["OGID"],
            "name_ru": card.get("labels", {}).get("ru"),
            "sex": next((SEX[s] for s in card.get("sex", []) if s in SEX), None),
            "country": r["CY"] or None, "death_date": next(iter(dd)) if len(dd) == 1 else None,
            "split": split_of(key),
        })
        lat = float(r["LAT"]) if r["LAT"].strip() else None
        lon = float(r["LG"]) if r["LG"].strip() else None
        bad = lon is not None and (abs(lon) > 180 or (r["CY"] == "FR" and r["PLACE"].upper() == "PARIS" and lon < 0))
        births.append({
            "ext_key": key, "source_id": "ogdb", "source_ref": r["OGID"], "birth_date": date, "birth_time": time,
            "tz_offset_min": 0 if is_ut else parse_tzo(r["TZO"]), "time_is_ut": is_ut,
            "place_name": r["PLACE"] or None, "lat": lat, "lon": None if lon is not None and abs(lon) > 180 else lon,
            "coords_suspect": bool(bad), "time_origin": "OGDB: " + (r["GQID"] or r["MUID"] or "без номера серии"),
        })

    saved = post("persons", persons, "ext_key", returning=True)
    id_of = {p["ext_key"]: p["id"] for p in saved}
    id_of_qid = {p["wikidata_qid"]: p["id"] for p in saved if p["wikidata_qid"]}
    for b in births:
        b["person_id"] = id_of[b.pop("ext_key")]
    post("births", births, "person_id,source_id")

    rows, keys = [], set()
    for e in events:
        pid = id_of_qid.get(e["QID"])
        if pid is None or e["PRECISION"] not in PRECISION or not re.match(r"\d{4}-\d\d-\d\d$", e["DATE"]):
            continue
        kind = "divorce" if e["KIND"] == "marriage_end" and e["EXTRA"] == "Q93190" else e["KIND"]
        k = (pid, kind, e["DATE"], e["REF"])
        if k in keys:
            continue
        keys.add(k)
        rows.append({"person_id": pid, "source_id": "wikidata", "source_ref": e["REF"],
                     "category": CATEGORY[kind], "kind": kind, "event_date": e["DATE"],
                     "date_precision": PRECISION[e["PRECISION"]],
                     "details": {"extra": e["EXTRA"]} if e["EXTRA"] else None})
    post("events", rows, "person_id,source_id,kind,event_date,source_ref")
    print(f"persons {len(persons)} (with Wikidata id {len(id_of_qid)}), births {len(births)}, events {len(rows)}")


if __name__ == "__main__":
    main()
