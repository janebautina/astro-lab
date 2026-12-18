"""Registered test of one rule on an independent sample: awards fall in numerological personal year 8.
Sample: Wikidata people with a day-precise birth date and dated awards, not present in Astro-Databank or OGDB.
Protocol: REGISTRATION.md.

    python run.py --count   numbers of people and events after exclusions; no outcome is computed.
    python run.py --check   same statistic on the Astro-Databank people ALREADY analysed (experiment 17); not a test.
    python run.py           the registered analysis; refuses to run until the file REGISTERED exists here.
"""
import collections
import csv
import datetime
import glob
import os
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
ADB_XML = os.path.join(ROOT, "data/raw/adb/unz/adb_export_261214_0930.xml")
PERMUTATIONS = 10_000
SEED = 20270103
CHECK, COUNT = "--check" in sys.argv, "--count" in sys.argv
if not CHECK and not COUNT and not os.path.exists(os.path.join(HERE, "REGISTERED")):
    sys.exit("Not registered yet: create the file REGISTERED with the registry URL before running the analysis.")


def tokens(name):
    s = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode().lower()
    return set(re.findall(r"[a-z]{3,}", s))


def adb_entries():
    """(adb_id, birth date or None, family-name tokens, {prize years}) for every Astro-Databank entry."""
    for _, e in ET.iterparse(ADB_XML):
        if e.tag != "adb_entry":
            continue
        pub = e.find("public_data")
        bd = pub.find("bdata")
        d0 = bd.find("sbdate") if bd is not None else None
        born = None
        if d0 is not None and d0.get("ccalendar") == "g":
            try:
                born = datetime.date(int(d0.get("iyear")), int(d0.get("imonth")), int(d0.get("iday")))
            except (TypeError, ValueError):
                born = None
        family = tokens((pub.findtext("sflname") or "").split(",")[0])
        years = set()
        for x in e.findall("research_data/events/event"):
            d = x.find("event_data/sbdate")
            code = x.get("sevcode") or ""
            if d is not None and d.get("ccalendar") == "g" and int(d.get("iyear") or 0):
                years.add((code, int(d.get("iyear")), int(d.get("iday") or 0)))
        yield e.get("adb_id"), born, family, years
        e.clear()


def known_people():
    """Birth date -> set of family-name tokens of Astro-Databank and OGDB records born on that date."""
    known = collections.defaultdict(set)
    for _, born, family, _ in adb_entries():
        if born is not None:
            known[born.isoformat()] |= family
    for r in csv.DictReader(open(os.path.join(ROOT, "data/raw/ogdb/ogdb-time.csv"), encoding="utf-8"), delimiter=";"):
        for field in ("DATE", "DATE-UT"):                    # both, since they can differ by one day
            if r[field]:
                known[r[field][:10]] |= tokens(r["FNAME"])
    return known


def load_wikidata():
    """Returns birth (year, month, day) per person and the list of distinct award years per person."""
    ogdb_qids = {r["QID"] for r in csv.DictReader(open(os.path.join(ROOT, "data/interim/ogdb_wikidata.csv"), encoding="utf-8"), delimiter=";")}
    known = known_people()
    folder = os.path.join(ROOT, "data/raw/wikidata_awards")
    label = {}
    for path in glob.glob(os.path.join(folder, "*.labels.tsv")):
        for line in open(path, encoding="utf-8").read().split("\n")[1:]:
            if "\t" in line:
                p, lab = line.split("\t", 1)
                label[p.rsplit("/", 1)[-1].rstrip(">")] = lab.rsplit('"@', 1)[0].strip('"')
    births, years = collections.defaultdict(set), collections.defaultdict(set)
    for path in sorted(glob.glob(os.path.join(folder, "[0-9][0-9][0-9][0-9].tsv"))):
        for line in open(path, encoding="utf-8").read().split("\n")[1:]:
            c = line.split("\t")
            if len(c) != 5:
                continue
            qid = c[0].rsplit("/", 1)[-1].rstrip(">")
            m, t = re.match(r'"(\d{4})-(\d\d)-(\d\d)T', c[1]), re.match(r'"(\d{4})-', c[2])
            if m and t and int(c[3]) >= 9:
                births[qid].add(tuple(map(int, m.groups())))
                years[qid].add(int(t.group(1)))
    stats = collections.Counter(fetched=len(births))
    people = []
    for qid in sorted(births):
        if len(births[qid]) != 1:
            stats["excluded: more than one birth date"] += 1
            continue
        y, m, d = next(iter(births[qid]))
        same_day = known.get(f"{y:04d}-{m:02d}-{d:02d}")
        if qid in ogdb_qids:
            stats["excluded: matched to OGDB by identifier"] += 1
        elif same_day is not None and (qid not in label or tokens(label[qid]) & same_day):
            stats["excluded: same birth date and family name as an ADB or OGDB record, or no English label"] += 1
        else:
            ev = sorted(a for a in years[qid] if 1700 <= a <= 2026 and 0 < a - y < 110)
            if ev:
                people.append((y, m, d, ev))
            else:
                stats["excluded: no award year in range"] += 1
    stats["people analysed"] = len(people)
    stats["events analysed"] = sum(len(p[3]) for p in people)
    return people, stats


def load_check():
    """Already analysed Astro-Databank people (AA/A, public figures): prize events of experiment 17, by year."""
    sys.path.insert(0, os.path.dirname(HERE))
    import engine
    used = set(engine.Data("adb-all").qids)
    people = []
    for adb_id, born, _, events in adb_entries():
        if "adb:" + adb_id in used and born is not None and born.year >= 1700:
            ev = sorted({y for code, y, day in events if day and engine.ADB_EVENTS["prize"](code) and 0 < y - born.year < 110})
            if ev:
                people.append((born.year, born.month, born.day, ev))
    return people, collections.Counter({"people analysed": len(people), "events analysed": sum(len(p[3]) for p in people)})


people, stats = load_check() if CHECK else load_wikidata()
print("CODE CHECK on already analysed Astro-Databank people" if CHECK else
      "COUNTS ONLY" if COUNT else "REGISTERED ANALYSIS on Wikidata people")
for k, v in stats.items():
    print(f"{k}: {v}")
if COUNT:
    by = collections.Counter(p[0] // 50 * 50 for p in people)
    print("people by half-century of birth:", sorted(by.items()))
    sys.exit()

# Personal year = 1 + (day + month + event year - 1) mod 9; it is 8 when (day + month + event year) mod 9 == 8.
key = np.array([(p[1] + p[2] + p[0]) % 9 for p in people])                 # day + month + birth year
ages = np.zeros((len(people), 9), dtype=np.int64)                          # events by (event year - birth year) mod 9
for i, p in enumerate(people):
    for a in p[3]:
        ages[i, (a - p[0]) % 9] += 1
total = ages.sum()
cohort = np.array([p[0] // 20 for p in people])
rows = np.arange(len(people))


def share(k):
    return ages[rows, (8 - k) % 9].sum() / total


def test(name, groups):
    rng = np.random.default_rng(SEED)
    obs, null = share(key), np.zeros(PERMUTATIONS)
    for r in range(PERMUTATIONS):
        k = key.copy()
        for g in groups:
            k[g] = key[g[rng.permutation(len(g))]]
        null[r] = share(k)
    p = (1 + (null >= obs).sum()) / (1 + PERMUTATIONS)
    diff, sd = obs - null.mean(), null.std()
    print(f"{name} | {len(people)} | {total} | {obs:.4f} | {null.mean():.4f} | {diff:+.4f} | {sd:.4f} | "
          f"{diff - 1.96 * sd:+.4f} to {diff + 1.96 * sd:+.4f} | {p:.4f}", flush=True)


print("test | people | events | observed | expected | difference | sd | 95% interval | p (one-sided)")
test("A1 award, personal year 8 (confirmatory)", [rows])
test("A1s same, reassignment within 20-year birth cohorts (secondary)", [np.flatnonzero(cohort == c) for c in np.unique(cohort)])
