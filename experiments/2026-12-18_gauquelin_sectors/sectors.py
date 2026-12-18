"""Experiment 13: Gauquelin sectors. Fast sector calculation under a date shift, and loading of people.

The sector is computed from the diurnal motion of the body: 36 sectors clockwise, sector 1 starts
at rising, 10 at upper culmination, 19 at setting, 28 at lower culmination (disc centre, no refraction).
"""
import os
import sys

import numpy as np
import swisseph as swe

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "2026-12-18_natal_scan"))
import natal  # noqa: E402
from natal import JD0, JD1  # noqa: E402

PLANETS = {"Марс": swe.MARS, "Юпитер": swe.JUPITER, "Сатурн": swe.SATURN, "Луна": swe.MOON}


class Table:
    """Daily table of tropical longitudes and latitudes."""
    def __init__(self):
        days = int(JD1 - JD0) + 2
        self.lon = {n: np.zeros(days) for n in PLANETS}
        self.lat = {n: np.zeros(days) for n in PLANETS}
        for d in range(days):
            for n, body in PLANETS.items():
                xx = swe.calc_ut(JD0 + d, body, swe.FLG_MOSEPH)[0]
                self.lon[n][d], self.lat[n][d] = xx[0], xx[1]

    def sector(self, name, jd, lat, lon):
        """Gauquelin sector (a number from 1 to 37, 37 excluded) for arrays jd, lat, lon."""
        t = jd - JD0
        i = np.floor(t).astype(int)
        f = t - i
        a, b = self.lon[name][i], self.lon[name][i + 1]
        lam = np.radians((a + f * ((b - a + 180) % 360 - 180)) % 360)
        beta = np.radians(self.lat[name][i] + f * (self.lat[name][i + 1] - self.lat[name][i]))
        c = (jd - 2451545.0) / 36525
        eps = np.radians(23.4392911 - 0.0130042 * c)
        ra = np.arctan2(np.sin(lam) * np.cos(eps) - np.tan(beta) * np.sin(eps), np.cos(lam))
        dec = np.arcsin(np.sin(beta) * np.cos(eps) + np.cos(beta) * np.sin(eps) * np.sin(lam))
        lst = np.radians((280.46061837 + 360.98564736629 * (jd - 2451545.0) + 0.000387933 * c * c + lon) % 360)
        h = (lst - ra + np.pi) % (2 * np.pi) - np.pi                       # hour angle, from -pi to pi
        h0 = np.arccos(np.clip(-np.tan(np.radians(lat)) * np.tan(dec), -1, 1))   # semi-arc above the horizon
        above = np.abs(h) <= h0
        up = 1 + 9 * (h + h0) / np.where(h0 > 0, h0, 1)                    # rising -> 1, culmination -> 10, setting -> 19
        hh = np.where(h < 0, h + 2 * np.pi, h)                             # below the horizon: from h0 to 2pi - h0
        down = 19 + 18 * (hh - h0) / np.where(np.pi - h0 > 0, 2 * (np.pi - h0), 1)
        return np.where(above, up, down)


def key_share(sector):
    """Share of people in the key sectors: 1-3 (after rising) and 10-12 (after culmination). The people axis is last."""
    s = np.floor(sector).astype(int)
    return (((s >= 1) & (s <= 3)) | ((s >= 10) & (s <= 12))).mean(axis=-1)


def wide_share(sector):
    """Extended sectors: 36, 1-3 and 9-12."""
    s = np.floor(sector).astype(int)
    return ((s == 36) | ((s >= 1) & (s <= 3)) | ((s >= 9) & (s <= 12))).mean(axis=-1)
