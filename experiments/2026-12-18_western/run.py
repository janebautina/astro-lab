"""Experiment 19: Western astrology. Definitions and procedure: PREREG.md."""
import os
import sys

import numpy as np
import swisseph as swe

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "2026-12-18_gauquelin_sectors"))
import engine  # noqa: E402
import sectors  # noqa: E402
from sectors import natal  # noqa: E402

PERMUTATIONS = 10_000
SEED = 20261218
F = swe.FLG_MOSEPH


def sep(a, b):
    """Angular distance between longitudes, 0..180."""
    return np.abs((a - b + 180) % 360 - 180)


# ---------- 1. Transits ----------
d = engine.Data("adb-all")
n = len(d.qids)
T0 = swe.julday(1600, 1, 1, 0.0)
days = int(swe.julday(2140, 1, 1, 0.0) - T0)
jup = np.array([swe.calc_ut(T0 + k, swe.JUPITER, F)[0][0] for k in range(days)])
sat = np.array([swe.calc_ut(T0 + k, swe.SATURN, F)[0][0] for k in range(days)])
sun = np.array([swe.calc_ut(j, swe.SUN, F)[0][0] for j in d.jd])
moon = np.array([swe.calc_ut(j, swe.MOON, F)[0][0] for j in d.jd])
venus = np.array([swe.calc_ut(j, swe.VENUS, F)[0][0] for j in d.jd])
ayan = np.array([swe.get_ayanamsa_ut(j) for j in d.jd])
asc = (d.lagna_lon + ayan) % 360                      # tropical ascendant from the sidereal one
# the MC depends only on sidereal time and the obliquity of the ecliptic
armc = np.radians([(swe.sidtime(j) * 15 + lo) % 360 for j, lo in zip(d.jd, d.geo_lon)])
eps = np.radians(23.4392911 - 0.0130042 * (d.jd - 2451545.0) / 36525)
mc = np.degrees(np.arctan2(np.sin(armc), np.cos(armc) * np.cos(eps))) % 360
desc = (asc + 180) % 360
i0 = int(np.argmin(np.abs(d.jd - 2440000)))
h = swe.houses(d.jd[i0], 0.0, float(d.geo_lon[i0]), b"P")[1]
print(f"людей: {n}; сверка MC с Swiss Ephemeris на одной карте: {mc[i0]:.3f} и {h[1]:.3f}")


def jupiter_near(points):
    def stat(chart, age):
        t = jup[np.floor(d.jd[chart] + age - T0).astype(int)]
        hit = np.zeros(len(chart), dtype=bool)
        for p in points:
            hit |= sep(t, p[chart]) <= 8
        return np.array([hit.mean()])
    return stat


def saturn_hard(chart, age):
    t = sat[np.floor(d.jd[chart] + age - T0).astype(int)]
    hit = np.zeros(len(chart), dtype=bool)
    for p in (sun, moon):
        s = sep(t, p[chart])
        hit |= (s <= 5) | (np.abs(s - 90) <= 5) | (s >= 175)
    return np.array([hit.mean()])


HEAD = "проверка | людей | событий | наблюдаемая доля | при перестановках | разность | ст. отклонение | p"
print("\n1. Транзиты\n" + HEAD)
for name, etype, stat in (("W1 брак: Юпитер у Венеры или десцендента", "marriage", jupiter_near((venus, desc))),
                          ("W2 смерть: Сатурн в напряжённом аспекте к Солнцу или Луне", "death", saturn_hard),
                          ("W3 тяжёлые события: Сатурн в напряжённом аспекте к Солнцу или Луне", "life_hardship", saturn_hard),
                          ("W4 работа и положение: Юпитер у MC или Солнца", "job", jupiter_near((mc, sun))),
                          ("W5 премия: Юпитер у MC или Солнца", "prize", jupiter_near((mc, sun)))):
    people, events, obs, null = engine.permutation_test(d, etype, stat, PERMUTATIONS, SEED)
    p = (1 + (null[:, 0] >= obs[0]).sum()) / (1 + PERMUTATIONS)
    print(f"{name} | {people} | {events} | {obs[0]:.4f} | {null[:, 0].mean():.4f} | {obs[0] - null[:, 0].mean():+.4f} | "
          f"{null[:, 0].std():.4f} | {p:.4f}", flush=True)

# ---------- 2. Houses of the birth chart ----------
rng = np.random.default_rng(SEED)
tab = sectors.Table()
keys, jd, la, lo, day, hold, cats = natal.load()


def angular(sector):
    s = np.floor(sector).astype(int)
    return (((s >= 34) & (s <= 36)) | ((s >= 7) & (s <= 9))).mean(axis=-1)


print("\n2. Дома 1 и 10\nпроверка | людей | наблюдаемая доля | при перестановках | разность | ст. отклонение | p")
for name, planet, group in (("H1 спортсмены: Марс", "Марс", "Vocation : Sports"), ("H2 военные: Марс", "Марс", "Vocation : Military"),
                            ("H3 политики: Юпитер", "Юпитер", "Vocation : Politics"), ("H4 учёные: Сатурн", "Сатурн", "Vocation : Science")):
    m = cats[group]
    j, a, b, dd = jd[m], la[m], lo[m], day[m]
    obs = angular(tab.sector(planet, j, a, b))
    bins = dd // (365.25 * 20)
    order = [np.flatnonzero(bins == x) for x in np.unique(bins)]
    null = np.zeros(PERMUTATIONS)
    for start in range(0, PERMUTATIONS, 100):
        donor = np.tile(dd, (100, 1))
        for idx in order:
            for r in range(100):
                donor[r, idx] = dd[rng.permutation(idx)]
        null[start:start + 100] = angular(tab.sector(planet, j + (donor - dd), a, b))
    p = (1 + (null >= obs).sum()) / (1 + PERMUTATIONS)
    print(f"{name} | {len(m)} | {obs:.4f} | {null.mean():.4f} | {obs - null.mean():+.4f} | {null.std():.4f} | {p:.4f}", flush=True)

# ---------- 3. Sun sign (descriptive) ----------
element = (np.floor(np.array([swe.calc_ut(x, swe.SUN, F)[0][0] for x in jd]) / 30).astype(int)) % 4   # 0 fire, 1 earth, 2 air, 3 water
bins = day // (365.25 * 20)
print("\n3. Стихия знака Солнца (описательно)\nгруппа | стихия | людей | наблюдаемая доля | у остальных людей тех же лет | разность | z")
for name, group, el in (("спортсмены", "Vocation : Sports", 0), ("военные", "Vocation : Military", 0),
                        ("актёры", "Vocation : Entertainment : Actor/ Actress", 0), ("писатели", "Vocation : Writers", 2),
                        ("учёные", "Vocation : Science", 1)):
    m = cats[group]
    inside = np.zeros(len(jd), dtype=bool)
    inside[m] = True
    exp = 0.0
    for x in np.unique(bins[m]):
        ref = (~inside) & (bins == x)
        exp += (bins[m] == x).sum() * ((element[ref] == el).mean() if ref.any() else 0.25)
    exp /= len(m)
    obs = (element[m] == el).mean()
    z = (obs - exp) / np.sqrt(exp * (1 - exp) / len(m))
    print(f"{name} | {['огонь', 'земля', 'воздух', 'вода'][el]} | {len(m)} | {obs:.4f} | {exp:.4f} | {obs - exp:+.4f} | {z:+.2f}")
