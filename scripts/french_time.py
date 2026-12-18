"""Перевод французского гражданского времени рождения во всемирное.

До 15.03.1891 в актах писали местное среднее время: UT = местное минус долгота/15 ч.
С 15.03.1891 действует единое время страны; его историю (парижское время, с 1911 года
гринвичское, летнее время с 1916 года) берём из базы часовых поясов, зона Europe/Paris.
Долгота и широта берутся по центру департамента.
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
    """Исключаем случаи, где правило времени неоднозначно."""
    if code in ("57", "67", "68") and 1871 <= local.year <= 1918:   # Эльзас и Лотарингия под Германией
        return False
    if 1940 <= local.year <= 1945:                                   # оккупация: разное время в двух зонах
        return False
    return True


def to_ut(local, lon):
    if local < UNIFIED:
        return local - datetime.timedelta(hours=lon / 15)
    offset = local.replace(tzinfo=PARIS).utcoffset()
    return local - offset
