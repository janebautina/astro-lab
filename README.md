# astro-lab

Statistical tests of traditional forecasting rules (Vedic and Western astrology, Four Pillars / BaZi,
Nine Star Ki, numerology) against dated life events of well-known people.
The manuscript is `paper/paper.md`.

## Layout

| Path | Content |
|---|---|
| `paper/` | Manuscript and review request |
| `experiments/<date>_<name>/` | One folder per experiment: protocol, script, log, result |
| `experiments/engine.py` | Shared data loading and permutation test |
| `astro/` | Chart and calendar calculations (Swiss Ephemeris, Lahiri ayanamsa, true nodes) |
| `scripts/` | Data download, matching and loading |
| `db/` | Database schema and the table of all results (`results.sql`) |
| `data/` | Raw and intermediate data; not in the repository |

## Languages

The project was run in Russian. English is provided as follows.

| Item | Language |
|---|---|
| `PREREG.md`, `RESULT.md`, `README.md` in experiment folders | English translation |
| `PREREG.ru.md`, `RESULT.ru.md`, `README.ru.md` | Russian original, unchanged; this is the record written at the time, and for `PREREG` it is the text written before the calculation |
| `REGISTRATION.md`, `DEVIATIONS.md` | English original (as registered on OSF) |
| Code comments and docstrings | English, except in the three registered scripts |
| `run.py` in the three `*_registered_*` folders | Unchanged: their SHA-256 checksums are recorded in the OSF registrations |
| `.log` and `.json` files, messages printed by scripts | Russian, unchanged: they are the recorded output of the runs |
| String constants in code (planet and sign names) | Russian, unchanged: they are keys in the stored data |

Where a translation and its original differ, the Russian original prevails.

## Glossary for logs and data keys

| Russian | English |
|---|---|
| людей | people |
| событий | events |
| карт | charts |
| перестановок | permutations |
| проверка | test |
| правило | rule |
| выборка | sample |
| наблюдаемая доля | observed share |
| ожидаемая доля | expected share |
| разность | difference |
| попадание | hit |
| обучающая часть | training part |
| отложенная часть | holdout part |
| подтверждено / не подтверждено | confirmed / not confirmed |
| порог | threshold |
| брак | marriage |
| развод | divorce |
| рождение ребёнка | birth of a child |
| смерть | death |
| награда, премия | award, prize |
| назначение | appointment |
| беда, несчастье | misfortune |
| Солнце, Луна | Sun, Moon |
| Марс, Меркурий, Юпитер, Венера, Сатурн | Mars, Mercury, Jupiter, Venus, Saturn |
| Раху, Кету | Rahu, Ketu (lunar nodes) |
| Овен, Телец, Близнецы, Рак, Лев, Дева | Aries, Taurus, Gemini, Cancer, Leo, Virgo |
| Весы, Скорпион, Стрелец, Козерог, Водолей, Рыбы | Libra, Scorpio, Sagittarius, Capricorn, Aquarius, Pisces |
| лагна | lagna (ascendant) |
| махадаша, антардаша | mahadasha, antardasha (major and sub-period) |
| сади-сати | Sade Sati |
| столп | pillar |
| личный год | personal year |
| число жизненного пути | life path number |

## Data sources and licences

- Code: MIT licence (see `LICENSE`). The licence covers code only, not data.
- Open Gauquelin Database: the site calls the data open and lists GPL, FDL and CC BY-SA 4.0, but no page says which
  licence covers the CSV export; the maintainer was asked on 19 Dec 2026; no reply yet. No OGDB file is in this repository.
- Wikidata: CC0. Wikipedia: text used only to extract dated events.
- Astro-Databank export: licensed; the data are confidential and are not in this repository.
  Only aggregate statistics are reported.
