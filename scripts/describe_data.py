"""Descriptive counts of the data quoted in paper/paper.md (sections 2.1-2.3, 3.1, 6).

Reads only local files under data/ (read-only), no network. Prints aggregate counts and shares only,
never an individual record (the Astro-Databank export is confidential).
Definitions follow the scripts that produced the data:
  OGDB and its Wikidata match ......... scripts/match_ogdb_wikidata.py, experiments/engine.py (Data)
  ADB counts and events ............... scripts/load_adb.py
  ADB-OGDB pairs ...................... scripts/match_adb_ogdb.py (data/interim/adb_ogdb.csv)
  OGDB minutes of the birth time ...... experiments/2026-12-17_birth_time_check/run.py
  ADB sample of the experiments ....... experiments/engine.py (load_adb)
  Wikipedia events .................... scripts/load_extracted.py, experiments/engine.py (BATCH)

Run:  .venv/bin/python scripts/describe_data.py   (writes paper/data_description.log)
"""
import collections
import csv
import datetime
import glob
import hashlib
import json
import os
import re

import xml.etree.ElementTree as ET

import swisseph as swe

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Copied unchanged from scripts/load_adb.py (importing it would read the Supabase keys in .env).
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

OGDB = "data/raw/ogdb/ogdb-time.csv"
OGDB_WD = "data/interim/ogdb_wikidata.csv"
ADB_XML = "data/raw/adb/unz/adb_export_261214_0930.xml"
ADB_OGDB = "data/interim/adb_ogdb.csv"
CHARTS = "data/interim/charts.jsonl"
WD_EVENTS = "data/interim/events.csv"
BATCH = "data/interim/extracted/msgbatch_01CreoGqKbT1Gja4KHyBVFgB.jsonl"   # main batch, as in experiments/engine.py
WIKI_DIR = "data/raw/wikipedia"
REVIEW = "data/interim/review_sample.csv"
SIGNS = ["ari", "tau", "gem", "can", "leo", "vir", "lib", "sco", "sag", "cap", "aqu", "pis"]

lines = []


def p(path):
    return os.path.join(ROOT, path)


def out(label, value, paper=None, note=""):
    if paper is None:
        verdict = "INFO"
        paper_s = "-"
    else:
        verdict = "MATCH" if str(value) == str(paper) else "DIFFERENT"
        paper_s = str(paper)
    line = f"{label} | {value} | {paper_s} | {verdict}" + (f" | {note}" if note else "")
    lines.append(line)
    print(line, flush=True)


def pct(a, b):
    return f"{100 * a / b:.1f}%" if b else "n/a"


def ogdb_part():
    rows = list(csv.DictReader(open(p(OGDB), encoding="utf-8"), delimiter=";"))
    out("2.1 OGDB records (rows of ogdb-time.csv)", f"{len(rows):,}", "24,539")
    out("2.1 OGDB distinct OGID", f"{len({r['OGID'] for r in rows}):,}")
    years = [int((r["DATE"] or r["DATE-UT"])[:4]) for r in rows if re.match(r"\d{4}", r["DATE"] or r["DATE-UT"])]
    out("2.1 OGDB birth years min-max (DATE, else DATE-UT)", f"{min(years)}-{max(years)}", "1572-1959")
    out("2.1 OGDB records born after 1959", f"{sum(y > 1959 for y in years):,}")
    no_time = sum(1 for r in rows if not re.search(r"\d\d:\d\d", r["DATE"]) and not re.search(r"\d\d:\d\d", r["DATE-UT"]))
    out("2.1 OGDB records with no time in DATE nor DATE-UT", f"{no_time:,}")

    matches = list(csv.DictReader(open(p(OGDB_WD), encoding="utf-8"), delimiter=";"))
    one = [m for m in matches if m["N_CANDIDATES"] == "1"]
    uses = collections.Counter(m["QID"] for m in one)
    out("2.1 OGDB records with a unique Wikidata match (one candidate, QID not shared; load_supabase.py/engine.py)",
        f"{sum(uses[m['QID']] == 1 for m in one):,}", "12,820")
    out("2.1 (variant) OGDB records with exactly one Wikidata candidate, QID possibly shared", f"{len(one):,}")
    qid_of = {m["OGID"]: m["QID"] for m in one if uses[m["QID"]] == 1}

    # 2.2 OGDB minutes: selection of experiments/2026-12-17_birth_time_check (engine.Data train + holdout)
    ogdb = {r["OGID"]: r for r in rows}
    people = []
    for line in open(p(CHARTS), encoding="utf-8"):
        c = json.loads(line)
        r = ogdb[c["ogid"]]
        if c["ogid"] in qid_of and (r["GQID"] or r["MUID"]):
            people.append(c["ogid"])
    local = [ogdb[o] for o in people if re.match(r"\d{4}-\d\d-\d\d \d\d:\d\d", ogdb[o]["DATE"])]
    on_hour = sum(int(r["DATE"][14:16]) == 0 for r in local)
    out("2.2 OGDB people in experiment 7 (series number, unique Wikidata match, chart)", f"{len(people):,}")
    out("2.2 OGDB people with civil (local) time", f"{len(local):,}", "7,639",
        "no condition on dated events in experiment 7; paper says 'and dated events'")
    out("2.2 OGDB civil times exactly on the hour", pct(on_hour, len(local)), "68.1%")
    return qid_of, {qid_of[o] for o in people}


def adb_part():
    known = list(csv.DictReader(open(p(ADB_OGDB), encoding="utf-8"), delimiter=";"))
    known_ids = {r["ADB_ID"] for r in known}
    entries = public = public_dated = aaa = 0
    ev_total = ev_day = 0
    minutes = collections.Counter()        # AA/A public figures with a recorded time
    minutes_exp = collections.Counter()    # the experiments' ADB sample (engine.load_adb, part 'all')
    n_exp = n_exp_not_ogdb = money_loss = 0
    sign = collections.Counter()
    sign_first = collections.Counter()
    n_checked = 0
    swe.set_sid_mode(swe.SIDM_LAHIRI)
    for _, e in ET.iterparse(p(ADB_XML)):
        if e.tag != "adb_entry":
            continue
        entries += 1
        pub = e.find("public_data")
        bd = pub.find("bdata")
        if pub.find("datatype").get("sdatatype") != "Public Figure":
            e.clear()
            continue
        public += 1
        rating = pub.findtext("roddenrating")
        if rating in ("AA", "A"):
            aaa += 1
        t = bd.find("sbtime") if bd is not None else None
        ttext = (t.text or "") if t is not None else ""
        m = re.match(r"(\d\d):(\d\d)", ttext)
        if rating in ("AA", "A") and m and t.get("time_unknown") not in ("1", "true", "y", "Y"):
            minutes["n"] += 1
            minutes["hour"] += int(m[2]) == 0
            minutes["not5"] += int(m[2]) % 5 != 0
        # experiments' sample, as engine.load_adb
        place = bd.find("place") if bd is not None else None
        if rating in ("AA", "A") and t is not None and t.get("jd_ut") and m and place is not None:
            lat, lon, jd = coord(place.get("slati")), coord(place.get("slong")), float(t.get("jd_ut"))
            if lat is not None and lon is not None and abs(lat) < 66 and swe.julday(1600, 1, 1) < jd < swe.julday(2026, 1, 1):
                n_exp += 1
                if e.get("adb_id") not in known_ids:
                    n_exp_not_ogdb += 1
                    for x in e.findall("research_data/events/event"):
                        d = x.find("event_data/sbdate")
                        if (x.get("sevcode") == "Financial : Lose significant money" and d is not None
                                and d.get("ccalendar") == "g" and int(d.get("iday") or 0)
                                and 1600 <= int(d.get("iyear")) <= 2026):
                            money_loss += 1
                    minutes_exp["n"] += 1
                    minutes_exp["hour"] += int(m[2]) == 0
                    minutes_exp["not5"] += int(m[2]) % 5 != 0
        # 3.1 tropical Sun and ascendant sign against the source's positions element
        pos = bd.find("positions") if bd is not None else None
        if t is not None and t.get("jd_ut") and m and place is not None and pos is not None:
            lat, lon = coord(place.get("slati")), coord(place.get("slong"))
            src_sun, src_asc = pos.get("sun_sign") or "", pos.get("asc_sign") or ""
            if lat is not None and lon is not None and src_sun in SIGNS and src_asc in SIGNS:
                jd = float(t.get("jd_ut"))
                sun = int(swe.calc_ut(jd, swe.SUN, swe.FLG_MOSEPH)[0][0] // 30)
                asc = int(swe.houses_ex(jd, lat, lon, b"W", 0)[1][0] // 30)
                ok_sun, ok_asc = SIGNS[sun] == src_sun, SIGNS[asc] == src_asc
                for c in ((sign,) if n_checked >= 20000 else (sign, sign_first)):
                    c["n"] += 1
                    c["sun"] += ok_sun
                    c["asc"] += ok_asc
                    c["both"] += ok_sun and ok_asc
                n_checked += 1
            else:
                sign["skipped_cusp_or_missing"] += 1
        # events, as scripts/load_adb.py (public figures with a valid birth date up to 2026)
        sb = bd.find("sbdate") if bd is not None else None
        date, _ = event_date(sb) if sb is not None else (None, None)
        if date and int(date[:4]) <= 2026:
            public_dated += 1
            seen = set()
            for x in e.findall("research_data/events/event"):
                d, precision = event_date(x.find("event_data/sbdate"))
                code = x.get("sevcode")
                kind = "death" if category(code) == "death" else code
                if not d or (kind, d, x.get("evn_id")) in seen:
                    continue
                seen.add((kind, d, x.get("evn_id")))
                ev_total += 1
                ev_day += precision == "day"
                if category(code) == "money":
                    sign["money_" + precision] += 1
                    if rating in ("AA", "A"):
                        sign["money_aaa_" + precision] += 1
        e.clear()

    out("2.1 ADB entries", f"{entries:,}", "82,738")
    out("2.1 ADB public figures", f"{public:,}", "73,034")
    out("2.1 ADB public figures with a valid birth date <= 2026 (load_adb.py)", f"{public_dated:,}")
    out("2.1 ADB public figures rated AA or A", f"{aaa:,}", "61,554")
    both = [r for r in known if r["ADB_TIME"] and r["OGDB_TIME"]]
    out("2.1 ADB-OGDB pairs (adb_ogdb.csv)", f"{len(known):,}", "7,719")
    out("2.1 pairs where both give a local time", f"{len(both):,}", "6,208")
    out("2.1 pairs whose local time agrees to the minute", f"{sum(r['ADB_TIME'] == r['OGDB_TIME'] for r in both):,}", "5,923")
    out("2.1 ADB AA/A with time, coords, |lat|<66, 1600-2026 (engine.load_adb, both parts)", f"{n_exp:,}", "60,101",
        "60,101 is the natal sample of natal_scan/natal.py (|lat|<60, Gregorian date), already in "
        "birth_month_control/run.log; the paper's '<66 deg, 1600-2026' describes the timing sample")
    out("2.1 ... of them not in OGDB", f"{n_exp_not_ogdb:,}", "52,928")
    out("2.2 ADB AA/A public figures with a recorded hh:mm time", f"{minutes['n']:,}")
    out("2.2 ADB AA/A times exactly on the hour", pct(minutes["hour"], minutes["n"]), "36.2%")
    out("2.2 ADB AA/A times not a multiple of 5 minutes", pct(minutes["not5"], minutes["n"]), "17.3%")
    out("2.2 (variant) on the hour, experiments' sample not in OGDB", pct(minutes_exp["hour"], minutes_exp["n"]))
    out("2.2 (variant) not multiple of 5, experiments' sample not in OGDB", pct(minutes_exp["not5"], minutes_exp["n"]))
    out("2.3 ADB events (load_adb.py rules)", f"{ev_total:,}", "104,079")
    out("2.3 ADB events with day precision", f"{ev_day:,}", "64,333")
    out("3.1 ADB records checked: first 20,000 in file order with time, coords, single published signs",
        f"{sign_first['n']:,}", "20,000")
    out("3.1 ... Sun sign agrees (first 20,000)", f"{sign_first['sun']:,}", "20,000")
    out("3.1 ... ascendant sign agrees (first 20,000)", f"{sign_first['asc']:,}", "20,000")
    out("3.1 (all eligible public figures) checked / Sun agrees / asc agrees",
        f"{sign['n']:,} / {sign['sun']:,} / {sign['asc']:,}")
    out("3.1 public figures with time+coords skipped (cusp 'x/y' or missing published sign)",
        f"{sign['skipped_cusp_or_missing']:,}")
    for prec in ("day", "month", "year"):
        out(f"6 (variant) ADB 'Financial' events of public figures (load_adb category money), {prec} precision",
            f"{sign['money_' + prec]:,}")
    out("6 (variant) ... same, AA/A only, day precision", f"{sign['money_aaa_day']:,}")
    out("6 (variant) ADB 'Financial : Lose significant money', day, experiments' sample not in OGDB (engine money_loss)",
        f"{money_loss:,}")


def events_part(qid_of, series):
    rows = list(csv.DictReader(open(p(WD_EVENTS), encoding="utf-8"), delimiter=";"))
    linked = set(qid_of.values())
    keys, prec = set(), collections.Counter()
    for e in rows:   # rule of scripts/load_supabase.py: linked people, precision 9-11, de-duplicated
        if e["QID"] not in linked or e["PRECISION"] not in ("9", "10", "11") or not re.match(r"\d{4}-\d\d-\d\d$", e["DATE"]):
            continue
        kind = "divorce" if e["KIND"] == "marriage_end" and e["EXTRA"] == "Q93190" else e["KIND"]
        if (e["QID"], kind, e["DATE"], e["REF"]) in keys:
            continue
        keys.add((e["QID"], kind, e["DATE"], e["REF"]))
        prec[e["PRECISION"]] += 1
    out("2.3 Wikidata events of uniquely linked OGDB people (load_supabase.py rule)", f"{len(keys):,}", "39,402")
    out("2.3 ... with day precision", f"{prec['11']:,}", "26,329")
    out("2.3 (variant) all rows of events.csv / with day precision",
        f"{len(rows):,} / {sum(r['PRECISION'] == '11' for r in rows):,}")

    recs = [json.loads(line) for line in open(p(BATCH), encoding="utf-8")]
    allev = [(r["id"], e) for r in recs for e in r["events"]]
    out("2.3 Wikipedia events in the main extraction batch", f"{len(allev):,}", "51,213")
    seen = set()
    for qid, e in allev:
        if qid in linked:
            seen.add((qid, e["kind"], e["date"], hashlib.sha256(e["quote"].encode()).hexdigest()[:16]))
    out("2.3 Wikipedia events after load_extracted.py dedup, people uniquely linked (engine.py rule)",
        f"{len(seen):,}", "51,020")
    seen_all = {(q, e["kind"], e["date"], hashlib.sha256(e["quote"].encode()).hexdigest()[:16]) for q, e in allev}
    out("2.3 Wikipedia events after dedup, all people in the batch", f"{len(seen_all):,}")

    texts = collections.defaultdict(list)
    for f in glob.glob(p(WIKI_DIR + "/*.txt")):
        texts[os.path.basename(f).split(".")[0]].append(f)
    def ws(t):
        return re.sub(r"\s+", " ", t).strip()

    found = collections.Counter()
    cache = {}
    for qid, e in allev:
        if qid not in cache:
            body = [open(f, encoding="utf-8", errors="replace").read() for f in texts.get(qid, [])]
            sent = [ws(re.sub(r"(?s)<ref[^>]*?/>|<ref.*?</ref>", "", b)) for b in body]   # refs removed, as extract_events.py
            cache = {qid: (body, sent, [b.lower() for b in sent])}
        body, sent, low = cache[qid]
        q = e["quote"]
        found["raw"] += any(q in b for b in body)
        found["sent"] += any(ws(q) in b for b in sent)
        found["sent_ci"] += any(ws(q).lower() in b for b in low)
    n = len(allev)
    out("2.3 quotation found in the person's articles: refs removed, whitespace collapsed, case ignored",
        f"{found['sent_ci']:,} of {n:,}", "51,163 of 51,213",
        "definition chosen after trying the two below; the original check is not on disk")
    out("2.3 (variant) same, case-sensitive", f"{found['sent']:,} of {n:,}")
    out("2.3 (variant) exact substring of the raw article file", f"{found['raw']:,} of {n:,}")

    review = list(csv.reader(open(p(REVIEW), encoding="utf-8-sig")))
    filled = sum(1 for r in review[1:] if len(r) > 7 and r[7].strip())
    out("2.3 pilot sample rows in review_sample.csv / rows with a verdict filled in",
        f"{len(review) - 1} / {filled}", "100 / 100", "97 correct, 3 doubtful, 0 wrong is not recorded in this file")

    money = collections.Counter()
    for qid, e in allev:
        tag = "linked" if qid in linked else "all"
        for t in (("all",) if tag == "all" else ("all", "linked")):
            money[(t, "cat")] += e["category"] == "money"
            money[(t, "kind")] += e["kind"] == "financial"
            money[(t, "cat_nyc")] += e["category"] == "money" and not e["year_from_context"]
    out("6 Wikipedia events with category 'money', uniquely linked people", f"{money[('linked', 'cat')]:,}", "95")
    out("6 (variant) ... same, year not taken from context", f"{money[('linked', 'cat_nyc')]:,}")
    out("6 (variant) Wikipedia events of kind 'financial', uniquely linked people", f"{money[('linked', 'kind')]:,}")
    out("6 (variant) category 'money', all people in the batch", f"{money[('all', 'cat')]:,}")
    out("6 (variant) category 'money', people of the OGDB experiments (series number, chart)",
        f"{sum(e['category'] == 'money' for q, e in allev if q in series):,}")
    ogid = {q: o for o, q in qid_of.items()}
    train = {q for q, o in ogid.items() if int(hashlib.sha256(("ogdb:" + o).encode()).hexdigest(), 16) % 100 >= 30}
    out("6 (variant) category 'money', uniquely linked people in the training part (70%)",
        f"{sum(e['category'] == 'money' for q, e in allev if q in train):,}")


def main():
    started = datetime.datetime.now().isoformat(timespec="seconds")
    qid_of, series = ogdb_part()
    events_part(qid_of, series)
    adb_part()
    inputs = [OGDB, OGDB_WD, ADB_XML, ADB_OGDB, CHARTS, WD_EVENTS, BATCH, WIKI_DIR + "/*.txt", REVIEW]
    header = [f"# scripts/describe_data.py run {started}",
              "# inputs: " + ", ".join(inputs),
              "# columns: label | recomputed value | paper value | verdict [| note]; INFO = no paper value"]
    with open(p("paper/data_description.log"), "w", encoding="utf-8") as f:
        f.write("\n".join(header + lines) + "\n")


if __name__ == "__main__":
    main()
