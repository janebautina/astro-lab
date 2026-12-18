"""Loading an Astro-Databank export (XML format 260911) into Supabase.

Run:  python scripts/load_adb.py data/raw/adb_sample/unz/z_sample_261110_1240.xml

Only facts are loaded: name, sex, date, time and place of birth, Rodden rating, kind of time
source, event dates. Texts by Astro-Databank editors (biographies, source notes,
event notes, categories, relationships) are copyrighted and do not go into the database.
Records of type "Anonymous" (private individuals) are skipped. The link to the record page is stored
in births.source_ref, as the source's terms require.
"""
import datetime
import os
import re
import sys
import xml.etree.ElementTree as ET

import swisseph as swe

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from load_rest import send  # noqa: E402
from load_supabase import post, split_of  # noqa: E402

RATINGS = {"AA", "A", "B", "C", "DD", "X"}
OWN_DEATH = re.compile(r"Death(,| by)|Other Death")


def coord(text):
    """'51n40' -> 51.6667, '0w05' -> -0.0833, '48n5112' -> with seconds."""
    m = re.match(r"(\d+)([nsew])(\d\d)(\d\d)?$", text or "")
    if not m:
        return None
    value = int(m[1]) + int(m[3]) / 60 + int(m[4] or 0) / 3600
    return round(-value if m[2] in "sw" else value, 4)


def category(code):
    top = code.split(":")[0].strip()
    if OWN_DEATH.match(code):
        return "death"
    if top.startswith("Death of") or "Crime" in top or top == "Family trauma":
        return "misfortune"
    if top == "Family" or top == "Other Family":
        return "children" if re.search(r"child|responsibilities", code, re.I) else "other"
    return {"Work": "career", "Relationship": "love", "Other Relationship": "love", "Financial": "money",
            "Health": "health", "Mental Health": "health"}.get(top, "other")


def event_date(node):
    y, m, d = (int(node.get(k) or 0) for k in ("iyear", "imonth", "iday"))
    precision = "day" if d else "month" if m else "year"
    try:
        if node.get("ccalendar") == "j":  # Julian calendar: the database stores the Gregorian date
            y2, m2, d2, _ = swe.revjul(swe.julday(y, m or 1, d or 1, 12.0, swe.JUL_CAL), swe.GREG_CAL)
            return datetime.date(y2, m2, d2).isoformat(), precision
        return datetime.date(y, m or 1, d or 1).isoformat(), precision
    except ValueError:
        return None, None


def main():
    path = sys.argv[1]
    post("sources", [{
        "id": "astro-databank", "url": "https://www.astro.com/astro-databank/",
        "license": "Astrodienst AG: лицензия ADB Export (платная подписка); данные конфиденциальны, "
                   "распространять нельзя; сбор страниц программой запрещён",
        "terms_read_on": "2026-12-17",
        "notes": "Лицензия SADBY1 (с обратной ссылкой), заказ от 18.12.2026, действует до 18.12.2027. "
                 "Загружен файл " + os.path.basename(path) + ". Раз в полгода обновлять и удалять записи "
                 "из списка deleted_records."}], "id")

    persons, births, events, skipped = [], [], [], 0
    for _, e in ET.iterparse(path):
        if e.tag != "adb_entry":
            continue
        pub, bd = e.find("public_data"), e.find("public_data/bdata")
        date, _ = event_date(bd.find("sbdate")) if bd is not None and bd.find("sbdate") is not None else (None, None)
        if pub.find("datatype").get("sdatatype") != "Public Figure" or not date or int(date[:4]) > 2026:
            skipped += 1
            e.clear()
            continue
        key = "adb:" + e.get("adb_id")
        own = [event_date(x.find("event_data/sbdate")) for x in e.findall("research_data/events/event")
               if OWN_DEATH.match(x.get("sevcode"))]
        death_days = {d for d, p in own if p == "day"}
        persons.append({"ext_key": key, "wikidata_qid": None, "name": pub.findtext("sflname") or pub.findtext("name"),
                        "name_ru": None, "sex": (pub.find("gender").get("csex") or "").upper() or None,
                        "country": bd.findtext("country"),
                        "death_date": next(iter(death_days)) if len(death_days) == 1 else None,
                        "split": split_of(key)})
        t = bd.find("sbtime")
        time = t.text if t is not None and re.match(r"\d\d:\d\d(:\d\d)?$", t.text or "") else None
        offset = None
        if time and t.get("jd_ut"):
            h, m, *s = (int(x) for x in time.split(":"))
            y, mo, d = (int(x) for x in date.split("-"))
            local_jd = datetime.date(y, mo, d).toordinal() + 1721424.5 + (h + m / 60 + (s[0] if s else 0) / 3600) / 24
            offset = round((local_jd - float(t.get("jd_ut"))) * 1440)
        place = bd.find("place")
        rating = pub.findtext("roddenrating")
        origin = pub.find("datatype").get("sdatasource")
        births.append({"ext_key": key, "source_id": "astro-databank", "source_ref": e.findtext("text_data/adb_link"),
                       "birth_date": date, "birth_time": time, "tz_offset_min": offset, "time_is_ut": False,
                       "place_name": place.text if place is not None else None,
                       "lat": coord(place.get("slati")) if place is not None else None,
                       "lon": coord(place.get("slong")) if place is not None else None,
                       "coords_suspect": False, "rodden_rating": rating if rating in RATINGS else None,
                       "time_origin": origin if rating in RATINGS else f"{origin}; оценка источника: {rating}",
                       "is_rectified": (origin or "").startswith("Rectified")})
        seen = set()
        for x in e.findall("research_data/events/event"):
            d, precision = event_date(x.find("event_data/sbdate"))
            code = x.get("sevcode")
            cat = category(code)
            kind = "death" if cat == "death" else code
            if not d or (kind, d, x.get("evn_id")) in seen:
                continue
            seen.add((kind, d, x.get("evn_id")))
            events.append({"ext_key": key, "source_id": "astro-databank", "source_ref": x.get("evn_id"),
                           "category": cat, "kind": kind, "event_date": d, "date_precision": precision,
                           "details": {"adb_code": code}})
        e.clear()

    id_of = {}
    for i in range(0, len(persons), 2000):
        for attempt in range(5):
            try:
                saved = post("persons", persons[i:i + 2000], "ext_key", returning=True)
                break
            except Exception as err:  # connection dropped: retry the batch
                print("persons: повтор после сбоя", err, flush=True)
        id_of.update({p["ext_key"]: p["id"] for p in saved})
    for row in births + events:
        row["person_id"] = id_of[row.pop("ext_key")]
    for i in range(0, len(births), 2000):
        send("births", births[i:i + 2000], "person_id,source_id")
    for i in range(0, len(events), 2000):
        send("events", events[i:i + 2000], "person_id,source_id,kind,event_date,source_ref")
    print(f"persons {len(persons)}, births {len(births)}, events {len(events)}, skipped {skipped}")


if __name__ == "__main__":
    main()
