"""Experiment 6: appointments during Jupiter's transit through the lagna sign, independent sample. See PREREG.md."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import engine  # noqa: E402

d = engine.Data("new")


def stat(chart, age):
    _, _, jup, _, _ = d.primitives(chart, age)
    return np.array([(jup == d.lagna[chart]).mean()])


people, events, obs, null = engine.permutation_test(d, "appointment", stat, 5000, 20261217)
p = (1 + (null[:, 0] >= obs[0]).sum()) / (1 + len(null))
print(f"людей {people}; событий {events}")
print(f"наблюдаемая доля {obs[0]:.4f}; при перестановках {null[:, 0].mean():.4f}; "
      f"разность {obs[0] - null[:, 0].mean():+.4f}; ст. отклонение {null[:, 0].std():.4f}; p {p:.4f}")
