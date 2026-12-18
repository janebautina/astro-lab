"""Conversion of French civil birth time to universal time.

Before 15.03.1891 records used local mean time: UT = local minus longitude/15 h.
From 15.03.1891 a single national time applies; its history (Paris time, Greenwich time
from 1911, summer time from 1916) is taken from the time zone database, zone Europe/Paris.
Longitude and latitude are taken at the centre of the department.
"""
import datetime
import json
import os
import zoneinfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARIS = zoneinfo.ZoneInfo("Europe/Paris")
UNIFIED = datetime.datetime(1891, 3, 15)


def departments():
    out = {}
    for b in json.load(open(os.path.join(ROOT, "data/interim/fr_departments.json")))["results"]["bindings"]:
        out.setdefault(b["code"]["value"].upper().lstrip("0"), (float(b["lat"]["value"]), float(b["lon"]["value"])))
    return out


def usable(local, code):
    """Exclude cases where the time rule is ambiguous."""
    if code in ("57", "67", "68") and 1871 <= local.year <= 1918:   # Alsace and Lorraine under Germany
        return False
    if 1940 <= local.year <= 1945:                                   # occupation: different time in the two zones
        return False
    return True


def to_ut(local, lon):
    if local < UNIFIED:
        return local - datetime.timedelta(hours=lon / 15)
    offset = local.replace(tzinfo=PARIS).utcoffset()
    return local - offset
