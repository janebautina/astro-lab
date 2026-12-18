# Preregistration: twelve date-only rules of five birth-date systems, tested on Wikidata biographies

Prepared 18 December 2026 for a public registry (OSF). Author: Evgeniya Bautina. Fourth registration of the project; earlier ones: osf.io/v4q32, osf.io/8bwyt, osf.io/2gjfq.

## 1. Background

The project tests whether rules of astrology and related systems place life events better than chance. Eighteen earlier experiments (58 confirmatory tests) were written down before computation in the project's files but were not deposited in a public registry; none passed its threshold. Three registered studies followed (21 tests); one test passed and failed to replicate. Because most of the earlier work was not publicly registered, this study repeats, under public registration and on people never analysed in the project, every earlier rule that can be computed from a birth date without a birth time.

## 2. Data already collected

Yes. On 18 December 2026 the author downloaded from Wikidata (CC0), for humans with a day-precise Gregorian birth date between 1800 and 2005: dates of death (P570), start dates of marriages (P580 on P26), birth dates of children (P569 of P40). Dated awards (P166 with P585) had been downloaded earlier the same day for registration osf.io/2gjfq.

Before registration only numbers of people and events were counted (script option `--count`, file `count.log`). No share, rate or test was computed on the deaths, marriages and children in any form. On the awards one rule was computed earlier (personal year 8, osf.io/2gjfq); it is not repeated here, and the two award rules below (W8, W12) were not computed on them. The code was run in full only on the Astro-Databank people already analysed (option `--check`, file `check.log`), where it reproduced the earlier figures closely (for example death in personal year 9: 0.1125, earlier 0.1129; death in palace 1 or 5: 0.2215, earlier 0.2215). The author cannot prove this to a third party.

## 3. Hypotheses

Each is one-sided: the events fall in the stated period more often than expected under reassignment of birth dates. The author expects that no rule will be confirmed.

| Test | System | Event | Rule |
|---|---|---|---|
| W1 | Numerology | death | personal year 9 |
| W2 | Numerology | marriage | personal year 2 or 6 |
| W3 | Numerology | birth of a child | personal year 3 or 6 |
| W4 | Four Pillars | marriage | branch of the year forms a six-harmony combination with the branch of the day of birth |
| W5 | Four Pillars | death | branch of the year clashes with the branch of the day of birth |
| W6 | Nine Star Ki | marriage | birth-year star stands in palace 4 or 7 |
| W7 | Nine Star Ki | death | birth-year star stands in palace 1 or 5 |
| W8 | Nine Star Ki | award | birth-year star stands in palace 9 |
| W9 | Jyotish | death | Sade Sati: Saturn in the sidereal sign of the natal Moon or in an adjacent sign |
| W10 | Western | death | Saturn within 5 degrees of conjunction, square or opposition to the natal Sun |
| W11 | Western | marriage | Jupiter within 8 degrees of natal Venus |
| W12 | Western | award | Jupiter within 8 degrees of the natal Sun |

Definitions are those of the earlier experiments (14, 15, 17, 18, 19), with these changes forced by the absence of birth times:

- Personal year = 1 + (birth day + birth month + calendar year of the event − 1) mod 9.
- Years of the Four Pillars and of Nine Star Ki start at Lichun (solar longitude 315 degrees). The day pillar is taken from the civil date of birth; births between 23:00 and midnight, which belong to the next day in this system, cannot be identified.
- Natal Sun and Venus are computed for 12:00 UT of the birth date (error up to about 1 and 1.5 degrees).
- W9 uses only people whose sidereal Moon sign (Lahiri) is the same from 14 hours before 00:00 UT to 12 hours after 24:00 UT of the birth date, so that the sign is certain in every time zone.
- W10, W11 and W12 are narrower than the earlier rules, which also used the natal Moon (W10), the descendant (W11) and the midheaven (W12); these points need a birth time.
- Transiting planets are computed for 12:00 UT of the event date. Swiss Ephemeris (Moshier), tropical zodiac for W10 to W12, Lahiri for W9.

## 4. Sample and exclusions

- People: Wikidata humans with exactly one day-precise Gregorian birth date, born 1800–2005. People born on 1 January are excluded, because this date is often a placeholder.
- Excluded, to keep the sample independent of the earlier ones: (a) people matched to the Open Gauquelin Database by Wikidata identifier; (b) people who share a birth date with any Astro-Databank or OGDB record and whose English label contains a word (three letters or more, accents removed) of that record's family name; (c) people who share a birth date with such a record and have no English label.
- W1 to W3 use the calendar year of the event (date precision year or finer). Distinct years per person; death only if all statements give one year.
- W4 to W12 use events dated to the day, other than 1 January. Distinct dates per person; death only if there is exactly one such date and one year.
- Ages: death and award above 0 and below 110 years; marriage from 12 to below 100; birth of a child from 12 to below 80.

Counted before registration (`count.log`):

| Kind of event | People downloaded | More than one birth date | Born on 1 January | Matched to OGDB by identifier | Excluded by rule (b) or (c) | People kept |
|---|---|---|---|---|---|---|
| Deaths | 2,130,548 | 34,424 | 13,554 | 11,569 | 203,780 | 1,867,221 |
| Marriages | 169,992 | 2,947 | 558 | 678 | 9,395 | 156,414 |
| Births of children | 267,922 | 5,180 | 1,193 | 1,605 | 14,299 | 245,645 |
| Awards | 293,464 | 6,000 | 3,246 | 3,137 | 24,144 | 256,937 |

| Test | People | Events |
|---|---|---|
| W1 death: personal year 9 | 1,854,883 | 1,854,883 |
| W2 marriage: personal year 2 or 6 | 156,283 | 175,593 |
| W3 childbirth: personal year 3 or 6 | 245,139 | 467,503 |
| W4 marriage: year branch in six-harmony with day branch | 104,051 | 113,445 |
| W5 death: year branch clashes with day branch | 1,707,327 | 1,707,327 |
| W6 marriage: nine palaces, palace 4 or 7 | 104,051 | 113,445 |
| W7 death: nine palaces, palace 1 or 5 | 1,707,327 | 1,707,327 |
| W8 award: nine palaces, palace 9 | 64,908 | 98,322 |
| W9 death: Sade Sati | 151,539 | 151,539 |
| W10 death: Saturn in hard aspect to natal Sun | 1,707,327 | 1,707,327 |
| W11 marriage: Jupiter within 8 deg of natal Venus | 104,051 | 113,445 |
| W12 award: Jupiter within 8 deg of natal Sun | 64,908 | 98,322 |

People kept who have no event of the required precision or age are not part of a test, so the numbers per test are smaller.

## 5. Analysis

Statistic: share of events that fall in the stated period. Null: the birth dates are reassigned at random among the people of the test, each person's ages at the events being kept (in years for W1 to W3, in days for W4 to W12). 10,000 reassignments, seed 20270104. p = (1 + b)/(1 + 10,000), where b is the number of reassignments with a share at least as large as the observed one.

Threshold: p < 0.05/12 = 0.00417 for each test (Bonferroni).

The samples are large, so differences far too small to matter, including small artefacts of how dates are recorded, can pass the threshold. The outcome of each test is therefore fixed in advance as one of three:

- p ≥ 0.00417: not confirmed.
- p < 0.00417 and observed share at least 1.02 times the expected share: confirmed.
- p < 0.00417 and ratio below 1.02: a difference is detected but it is below the material size; reported as such and not as support for the rule.

Observed and expected share, standard deviation of the null, 95% interval and ratio are reported for every test whatever the outcome.

Secondary, descriptive, for every test: the same computation with reassignment restricted to people born in the same 20-year interval. If the main and the secondary p-value of a test fall on different sides of the threshold, this is reported and the result is treated as not robust.

Script `run.py`, SHA-256 `3ed3e7d0a391038bc21dc7fca793c2a5fc2a41f8a47b55ab51e4a59623c290e3`; it refuses to run the analysis until a file with the registry address exists.

## 6. Limits stated in advance

- No birth times: rules that need the ascendant, houses, divisional charts, planetary periods or Gauquelin sectors cannot be tested here. They were tested in registration osf.io/8bwyt and in the earlier unregistered experiments.
- The noon approximation and the unknown hour of birth dilute any true effect in W4 to W12; the test of W9 is restricted to people for whom the Moon sign is certain.
- The Nine Star Ki palace depends only on the person's age counted in Lichun years. The null keeps the age in days and moves the birth date within the year, so W6 to W8 compare the rule with neighbouring ages and have less power than the other tests.
- Wikidata is uneven by country, period and occupation; dates can be wrong, and old dates may be recorded in the Julian calendar under a Gregorian label.
- Marriage start dates and children's birth dates are present for a small part of the people.
- Exclusion of Astro-Databank people relies on birth date and family name; a person whose name is spelled very differently could remain.
- The same people can appear in several tests; the tests are not independent of one another.
- Code and protocol were written with an AI system (Claude, Anthropic) at the author's direction.
