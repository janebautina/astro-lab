"""Experiment 17: numerology. Definitions and procedure: PREREG.md."""
import datetime
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "2026-12-18_natal_scan"))
import engine  # noqa: E402
import natal  # noqa: E402

PERMUTATIONS = 10_000
SEED = 20261218
EPOCH = datetime.date(1970, 1, 1).toordinal()


def root(n):
    """Reduction to a single digit 1..9."""
    return 1 + (n - 1) % 9


def ymd(ordinal):
    dates = (np.asarray(ordinal) - EPOCH).astype("datetime64[D]")
    y = dates.astype("datetime64[Y]").astype(int) + 1970
    m = dates.astype("datetime64[M]").astype(int) % 12 + 1
    dd = (dates - dates.astype("datetime64[M]")).astype(int) + 1
    return y, m, dd


keys, _, _, _, day, _, cats = natal.load()
year, mon, dom = ymd(day)
assert (year[0], mon[0], dom[0]) == datetime.date.fromordinal(int(day[0])).timetuple()[:3]
dm = dom + mon                      # day plus month of birth
life_path = root(dm + year)
print(f"людей: {len(keys)}; числа жизненного пути 1..9: {np.bincount(life_path, minlength=10)[1:].tolist()}")

# ---------- 1. Personal year and events ----------
d = engine.Data("adb-all")
by_key = {k: i for i, k in enumerate(keys)}
idx = np.array([by_key.get(q, -1) for q in d.qids])
print(f"людей с событиями в выборке: {len(d.qids)}; из них с датой рождения: {int((idx >= 0).sum())}")
b_ord = np.where(idx >= 0, day[idx], 0)
b_dm = np.where(idx >= 0, dm[idx], 0)
have = idx >= 0

print("\n1. Личный год и события")
print("проверка | людей | событий | наблюдаемая доля | при перестановках | разность | ст. отклонение | p | доли личных лет 1..9")
rng = np.random.default_rng(SEED)
for name, etype, hit in (("N1 брак: личный год 2 или 6", "marriage", (2, 6)), ("N2 смерть: личный год 9", "death", (9,)),
                         ("N3 тяжёлые события: личный год 9", "life_hardship", (9,)),
                         ("N4 работа и положение: личный год 1 или 8", "job", (1, 8)),
                         ("N5 премия: личный год 8", "prize", (8,)), ("N6 ребёнок: личный год 3 или 6", "child", (3, 6))):
    _, owner, age = d.events(etype)
    keep = have[owner]
    owner, age = owner[keep], age[keep]
    delta = np.round(d.jd[owner] + age - 1721425.0).astype(np.int64) - b_ord[owner]   # days from the birthday to the event
    people = np.unique(owner)
    pos = np.searchsorted(people, owner)
    mask = np.isin(np.arange(10), hit)

    def personal_year(chart):
        return root(b_dm[chart] + ymd(b_ord[chart] + delta)[0])

    py = personal_year(owner)
    obs = mask[py].mean()
    null = np.array([mask[personal_year(people[rng.permutation(len(people))][pos])].mean() for _ in range(PERMUTATIONS)])
    p = (1 + (null >= obs).sum()) / (1 + PERMUTATIONS)
    shares = " ".join(f"{(py == k).mean():.4f}" for k in range(1, 10))
    print(f"{name} | {len(people)} | {len(age)} | {obs:.4f} | {null.mean():.4f} | {obs - null.mean():+.4f} | "
          f"{null.std():.4f} | {p:.4f} | {shares}", flush=True)

# ---------- 2. Life path number and occupation ----------
print("\n2. Число жизненного пути и род занятий")
print("проверка | людей | наблюдаемая доля | при перестановках | разность | ст. отклонение | p")


def null_counts(members, permutations):
    """Number of people in the group with each life path number when day and month are permuted within the group."""
    y, s = year[members], dm[members]
    out = np.zeros((permutations, 10))
    for r in range(permutations):
        out[r] = np.bincount(root(rng.permutation(s) + y), minlength=10)
    return out


for name, group, number in (("P1 политики: 1", "Vocation : Politics", 1),
                            ("P2 актёры: 3", "Vocation : Entertainment : Actor/ Actress", 3),
                            ("P3 учёные: 7", "Vocation : Science", 7), ("P4 предприниматели: 8", "Vocation : Business", 8)):
    m = cats[group]
    obs = (life_path[m] == number).mean()
    null = null_counts(m, PERMUTATIONS)[:, number] / len(m)
    p = (1 + (null >= obs).sum()) / (1 + PERMUTATIONS)
    print(f"{name} | {len(m)} | {obs:.4f} | {null.mean():.4f} | {obs - null.mean():+.4f} | {null.std():.4f} | {p:.4f}", flush=True)

# ---------- 3. Free scan ----------
zs = []
for group, m in cats.items():
    if len(m) < 300:
        continue
    null = null_counts(m, 1000)[:, 1:]
    obs = np.bincount(life_path[m], minlength=10)[1:]
    z = (obs - null.mean(axis=0)) / null.std(axis=0)
    zs += [(abs(v), v, group, k + 1, int(obs[k]), float(null.mean(axis=0)[k])) for k, v in enumerate(z)]
zs.sort(reverse=True)
a = np.array([v[0] for v in zs])
print(f"\n3. Свободный перебор: сочетаний {len(a)}; |z|>2: {int((a > 2).sum())} (ожидается {len(a) * 0.0455:.1f}); "
      f"|z|>3: {int((a > 3).sum())} (ожидается {len(a) * 0.0027:.1f}); наибольшее |z|: {a[0]:.2f}")
for _, v, group, k, o, e in zs[:5]:
    print(f"  {group} | число {k} | z = {v:+.2f} | наблюдается {o} | ожидается {e:.1f}")
