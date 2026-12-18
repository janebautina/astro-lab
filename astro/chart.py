"""Vedic chart calculation: Swiss Ephemeris, Lahiri ayanamsa, true nodes.

Computes: the lagna (ascendant), positions of the nine grahas (sign, degree, nakshatra, pada, house,
retrogradation), the navamsha (D9) and the Vimshottari periods (mahadasha and antardasha).
Houses: by sign from the lagna (whole sign).

Ephemeris: the Moshier model built into the library (no ephemeris files needed);
the difference from the full Swiss Ephemeris files on these dates is about one arcsecond.

Test run:  python astro/chart.py 1924-04-24 19:00 48.86 2.3488   (universal time)
"""
import datetime
import sys

import swisseph as swe

SIGNS = ["Овен", "Телец", "Близнецы", "Рак", "Лев", "Дева",
         "Весы", "Скорпион", "Стрелец", "Козерог", "Водолей", "Рыбы"]
NAKSHATRAS = ["Ашвини", "Бхарани", "Криттика", "Рохини", "Мригашира", "Ардра", "Пунарвасу", "Пушья",
              "Ашлеша", "Магха", "Пурва-пхалгуни", "Уттара-пхалгуни", "Хаста", "Читра", "Свати",
              "Вишакха", "Анурадха", "Джьештха", "Мула", "Пурва-ашадха", "Уттара-ашадха", "Шравана",
              "Дхаништха", "Шатабхиша", "Пурва-бхадрапада", "Уттара-бхадрапада", "Ревати"]
GRAHAS = {"Солнце": swe.SUN, "Луна": swe.MOON, "Марс": swe.MARS, "Меркурий": swe.MERCURY,
          "Юпитер": swe.JUPITER, "Венера": swe.VENUS, "Сатурн": swe.SATURN, "Раху": swe.TRUE_NODE}
# Order and length (years) of the Vimshottari periods, starting from the ruler of Ashwini
DASHA = [("Кету", 7), ("Венера", 20), ("Солнце", 6), ("Луна", 10), ("Марс", 7),
         ("Раху", 18), ("Юпитер", 16), ("Сатурн", 19), ("Меркурий", 17)]
YEAR_DAYS = 365.25
NAK_SPAN = 360 / 27
FLAGS = swe.FLG_MOSEPH | swe.FLG_SIDEREAL | swe.FLG_SPEED

swe.set_sid_mode(swe.SIDM_LAHIRI)


def julian_day(moment_ut):
    hour = moment_ut.hour + moment_ut.minute / 60 + moment_ut.second / 3600
    return swe.julday(moment_ut.year, moment_ut.month, moment_ut.day, hour)


def place(lon, lagna_sign=None):
    sign = int(lon // 30)
    nak = int(lon // NAK_SPAN)
    out = {"lon": round(lon, 4), "sign": sign, "sign_name": SIGNS[sign], "deg_in_sign": round(lon % 30, 4),
           "nakshatra": NAKSHATRAS[nak], "pada": int((lon % NAK_SPAN) // (NAK_SPAN / 4)) + 1,
           "navamsa_sign": int(lon // (30 / 9)) % 12}
    if lagna_sign is not None:
        out["house"] = (sign - lagna_sign) % 12 + 1
    return out


def positions(jd):
    """Sidereal longitudes of the grahas at the moment jd (also suitable for transits)."""
    out = {}
    for name, body in GRAHAS.items():
        xx, _ = swe.calc_ut(jd, body, FLAGS)
        out[name] = (xx[0] % 360, xx[3] < 0)
    out["Кету"] = ((out["Раху"][0] + 180) % 360, out["Раху"][1])
    return out


def vimshottari(moon_lon, birth_ut, levels=2, horizon_years=120):
    """Periods from birth: a list of (level, ruler, start, end)."""
    nak = int(moon_lon // NAK_SPAN)
    passed = (moon_lon % NAK_SPAN) / NAK_SPAN
    first = nak % 9
    start = birth_ut - datetime.timedelta(days=DASHA[first][1] * YEAR_DAYS * passed)
    end_all = birth_ut + datetime.timedelta(days=horizon_years * YEAR_DAYS)
    periods = []
    i = first
    while start < end_all:
        lord, years = DASHA[i % 9]
        end = start + datetime.timedelta(days=years * YEAR_DAYS)
        periods.append((1, lord, start, end))
        if levels >= 2:
            sub_start = start
            for k in range(9):
                sub_lord, sub_years = DASHA[(i + k) % 9]
                sub_end = sub_start + datetime.timedelta(days=years * sub_years / 120 * YEAR_DAYS)
                periods.append((2, f"{lord}/{sub_lord}", sub_start, sub_end))
                sub_start = sub_end
        start = end
        i += 1
    return [p for p in periods if p[3] > birth_ut]


def chart(birth_ut, lat, lon):
    """birth_ut: datetime in universal time; lat, lon in degrees, east and north positive."""
    jd = julian_day(birth_ut)
    _, ascmc = swe.houses_ex(jd, lat, lon, b"W", swe.FLG_SIDEREAL)
    lagna = place(ascmc[0] % 360)
    grahas = {}
    for name, (glon, retro) in positions(jd).items():
        grahas[name] = place(glon, lagna["sign"]) | {"retrograde": retro and name not in ("Раху", "Кету")}
    return {"jd_ut": jd, "ayanamsa": round(swe.get_ayanamsa_ut(jd), 4), "lagna": lagna, "grahas": grahas,
            "dasha": vimshottari(grahas["Луна"]["lon"], birth_ut)}


def dasha_on(periods, moment):
    """The mahadasha and antardasha in effect at the given moment."""
    return [p[1] for p in periods if p[2] <= moment < p[3]]


if __name__ == "__main__":
    date, time, lat, lon = sys.argv[1:5]
    born = datetime.datetime.fromisoformat(f"{date} {time}")
    c = chart(born, float(lat), float(lon))
    print(f"Айанамша Лахири: {c['ayanamsa']}")
    print(f"Лагна: {c['lagna']['sign_name']} {c['lagna']['deg_in_sign']:.2f}°, {c['lagna']['nakshatra']}")
    for name, g in c["grahas"].items():
        print(f"{name:9} {g['sign_name']:9} {g['deg_in_sign']:6.2f}°  дом {g['house']:2}  "
              f"{g['nakshatra']} {g['pada']}  D9: {SIGNS[g['navamsa_sign']]}{'  (R)' if g['retrograde'] else ''}")
    print("Махадаши:")
    for level, lord, start, end in c["dasha"]:
        if level == 1:
            print(f"  {lord:9} {start:%Y-%m-%d} — {end:%Y-%m-%d}")
