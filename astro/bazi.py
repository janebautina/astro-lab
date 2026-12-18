"""Four Pillars (BaZi): day and year pillars and the relations between them.

Conventions:
- The year starts at Lichun (solar longitude 315 degrees), not at the Chinese New Year.
- The day starts at 23:00 local mean solar time (the hour of the Rat).
- Day number in the sexagenary cycle: (Julian day number + 49) mod 60; 0 = jia-zi.
  Check: 1 January 2000 = wu-wu (54).
- Stems 0..9: jia, yi, bing, ding, wu, ji, geng, xin, ren, gui. Element of a stem = stem // 2:
  0 wood, 1 fire, 2 earth, 3 metal, 4 water.
- Branches 0..11: zi, chou, yin, mao, chen, si, wu, wei, shen, you, xu, hai.
"""
import numpy as np
import swisseph as swe

BRANCH_ELEMENT = np.array([4, 2, 0, 0, 2, 1, 1, 2, 3, 3, 2, 4])   # main element of the branch
_Y0, _Y1 = 1500, 2200
LICHUN = np.array([swe.solcross_ut(315.0, swe.julday(y, 1, 1, 0.0), swe.FLG_MOSEPH) for y in range(_Y0, _Y1)])


def day_pillar(jd_ut, geo_lon):
    """Stem and branch of the day of birth."""
    local = jd_ut + geo_lon / 360                      # local mean solar time
    n = np.floor(local + 0.5 + 1 / 24).astype(np.int64)  # the day starts at 23:00
    idx = (n + 49) % 60
    return idx % 10, idx % 12


def year_pillar(jd_ut):
    """Stem and branch of the year, counted from Lichun."""
    year = _Y0 - 1 + np.searchsorted(LICHUN, jd_ut, side="right")
    return (year - 4) % 10, (year - 4) % 12


def controls(element):
    """The element that the given one controls: wood -> earth -> water -> fire -> metal -> wood."""
    return (element + 2) % 5


def six_harmony(branch):
    """The branch that forms a combination (liu-he) with the given one: zi-chou, yin-hai, mao-xu, chen-you, si-shen, wu-wei."""
    return (13 - branch) % 12


def clash(branch):
    """The branch that clashes with the given one (chong)."""
    return (branch + 6) % 12


def month_and_luck(jd_ut, year_stem, male):
    """Month pillar and luck pillars for one birth.

    The month starts at a "jie" (solar longitude 315 + 30k degrees); the first month is yin (branch 2).
    Stem of the first month: (year stem mod 5) * 2 + 2.
    Direction: a man in a yang year and a woman in a yin year go forward, otherwise backward.
    Starting age of the first luck pillar: days to the next (forward) or previous (backward) jie;
    three days count as one year.
    Returns (month pillar number 0..59, direction +1 or -1, starting age in days).
    """
    lon = swe.calc_ut(jd_ut, swe.SUN, swe.FLG_MOSEPH)[0][0]
    m = int(((lon - 315) % 360) // 30)
    stem, branch = ((year_stem % 5) * 2 + 2 + m) % 10, (2 + m) % 12
    index = (6 * stem - 5 * branch) % 60
    forward = (year_stem % 2 == 0) == bool(male)
    if forward:
        days = swe.solcross_ut((315 + 30 * (m + 1)) % 360, jd_ut, swe.FLG_MOSEPH) - jd_ut
    else:
        days = jd_ut - swe.solcross_ut((315 + 30 * m) % 360, jd_ut - 32, swe.FLG_MOSEPH)
    return index, (1 if forward else -1), days / 3 * 365.25


def lichun_year(jd_ut):
    """Year number counted from Lichun (the year starts at solar longitude 315 degrees)."""
    return _Y0 - 1 + np.searchsorted(LICHUN, jd_ut, side="right")


def nine_star(year):
    """Star of the year in the nine palaces method: 2000 -> 9, 2024 -> 3; one less each year."""
    return (10 - year % 9) % 9 + 1


def nine_palace(birth_year, event_year):
    """The palace (Lo Shu number 1..9) where the birth-year star stands in the year of the event.

    In a year with star C in the centre, palace p is occupied by star (C + p - 5) mod 9.
    """
    return (nine_star(birth_year) - nine_star(event_year) + 4) % 9 + 1
