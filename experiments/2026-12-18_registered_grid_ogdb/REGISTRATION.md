# Preregistration: fifteen rules from four systems on Open Gauquelin Database people

Prepared 18 December 2026 for a public registry (OSF). Author: Evgeniya Bautina. Companion to registration osf.io/v4q32.

## 1. Data already collected

Yes. The Open Gauquelin Database (OGDB, 24,539 timed births, open licence) and events of its people from Wikidata and Wikipedia are in the author's possession. Earlier work computed only Vedic period and transit rules and Gauquelin sectors on these people. The rules below were tested earlier on Astro-Databank people only (none confirmed) and were never computed on OGDB people. Before registration only numbers of people and events were counted. The code was run in full only on the Astro-Databank people already analysed, where it reproduced the earlier figures. On OGDB records only the data-loading part was executed, and each rule function was called once on 50 events to check that it runs; the returned values were discarded and no share or p-value was computed. The author cannot prove this to a third party.

## 2. Hypotheses (one-sided, the claim of each tradition)

| Code | System | Event | The event is more frequent when |
|---|---|---|---|
| G1 | Vedic | Death | Saturn transits the 12th, 1st or 2nd sidereal sign from the natal Moon (Sade Sati) |
| G2 | Vedic | Misfortune | same |
| G3 | Four Pillars | Marriage | the branch of the year is in six-harmony with the branch of the birth day |
| G4 | Four Pillars | Misfortune | the branch of the year clashes with the branch of the birth day |
| G5 | Western | Marriage | transiting Jupiter is within 8° of natal Venus or the descendant |
| G6 | Western | Misfortune | transiting Saturn is in conjunction, square or opposition (5°) to the natal Sun or Moon |
| G7 | Western | Appointment to a position | transiting Jupiter is within 8° of the natal midheaven or Sun |
| G8 | Western | Award | same |
| G9 | Numerology | Birth of a child | the personal year is 3 or 6 |
| G10 | Numerology | Appointment | the personal year is 1 or 8 |
| G11 | Numerology | Misfortune | the personal year is 9 |
| C1 | Numerology | Career | politicians have life path 1 more often |
| C2 | Numerology | Career | actors have life path 3 more often |
| C3 | Numerology | Career | scientists have life path 7 more often |
| C4 | Numerology | Career | executives have life path 8 more often |

Death under the Four Pillars clash and under the Saturn–Sun transit, and marriage, death and awards under personal years, are covered by registration osf.io/v4q32 and are not repeated. The author expects that no rule will be confirmed.

## 3. Definitions

Sidereal zodiac: Lahiri. Tropical longitudes, midheaven from sidereal time and obliquity, ascendant from the stored chart. Day pillar with the day starting at 23:00 local mean time; year starting at Lichun. Personal year: digit sum of birth day, birth month and event year reduced to 1–9, civil birth date. Life path: digit sum of the full birth date reduced to 1–9. "Misfortune": arrest, conviction, imprisonment, accident, injury, attack. Swiss Ephemeris, Moshier mode.

## 4. Analyses

G1–G11: the statistic is the share of events meeting the condition. Null: each person's set of event ages is reassigned to another person's chart (10,000 permutations, seed 20270102). C1–C4: all timed OGDB records with the occupation, born from 1583; null: day and month are shuffled among group members, the year is kept (10,000 permutations). p = (1 + b)/(1 + 10,000). A rule is confirmed if p < 0.0033 (0.05 / 15). Observed share, permutation mean and SD, and a 95% interval are reported for all fifteen whatever the outcome. A rule that is not confirmed is reported as not confirmed, with the upper limit of the interval, and not as proven absent.

Script `run.py`, SHA-256 `274e60c6f141f109cd759ae551578bee73a74c93a6aae75e697c840821f1f975`; it refuses to run until a file with the registry address exists.

## 5. Exclusions and sample size

People with a unique Wikidata match; events with a full date after birth; for death exactly one recorded date. Counted before registration: marriages 1,619 (1,294 people), deaths 9,153, misfortunes 1,043 (700), appointments 14,873 (2,887), awards 4,785 (2,021), births of children 2,183 (1,437); politicians 2,136, actors 1,825, scientists 1,207, executives 687.

Power is uneven: good for death and appointments, weak for marriage and misfortune (about a thousand events each).

## 6. Limits stated in advance

- For 6,853 of 24,539 OGDB records the local date field is empty; the date part of the universal time is used as the birth date.
- OGDB birth times are mostly rounded to the hour; the ascendant sign is wrong in about one chart in ten, which weakens G5 and G7.
- OGDB records carry no sex, so rules that depend on sex (spouse star, luck pillars) cannot be tested here.
- OGDB people were selected by Gauquelin for eminence; occupation groups are his.
- Events were extracted partly by a language model.
- Code and protocol were written with an AI system (Claude, Anthropic) at the author's direction.
