# Experiment 9. Divisional charts on records with a precise birth time

*English translation of the Russian original, `PREREG.ru.md`. The Russian text is the record written at the time.*

Written on 18.12.2026, before the calculation. Up to this point only the number of people and events had been counted.

## Why

Rules that use the lagna (ascendant) of divisional charts (variants C3 and B3 of experiments 2–4) could not be tested on the Open Gauquelin Database (OGDB): the time there is rounded to the hour, while the D10 and D7 lagna changes every 12–17 minutes (experiment 7). Here the same rules, and the navamsha rule for marriage, are tested on records where the time is recorded to the minute.

## Data

Astro-Databank export of 14.12.2026. The conditions are the same as in experiment 8 (public person, rating AA or A, not in the Open Gauquelin Database, events dated to the day, age up to 110 years), with one additional condition: **the minutes of the birth time are not a multiple of 5**. There are 10,010 such people.

| Event | Source code | People | Events |
|---|---|---|---|
| Marriage | "Relationship : Marriage" | 800 | 914 |
| Birth of a child | "Family : Change in family responsibilities" | 407 | 649 |
| New job or position | "Work : New Job", "Work : Gain social status" | 272 | 354 |

Check of the family code: of the 3,533 such events in the whole export, for 3,437 the note speaks of the birth of a child.

## Rules (set in advance, nothing is fitted)

Divisional charts according to Parashara. Navamsha D9: 9 parts of 3°20′ each, counted consecutively from Aries. Dashamsha D10: 10 parts; for odd signs the count starts from the sign itself, for even signs from the 9th. Saptamsha D7: 7 parts; for odd signs from the sign itself, for even signs from the 7th. Vimshottari periods as in the earlier experiments.

| Code | Event | Hit |
|---|---|---|
| N-MD, N-AD | Marriage | The lord of the mahadasha (antardasha) rules the D9 lagna or the 7th sign from it |
| S-MD, S-AD | Birth of a child | The lord of the mahadasha (antardasha) rules the D7 lagna or the 5th sign from it |
| T-MD, T-AD | Job, position | The lord of the mahadasha (antardasha) rules the 10th sign from the D10 lagna |

## Test

Six tests set in advance, with no fitting, so there is no split into a training part and a holdout part: the whole precise-time sample is used. The permutation test is the same (the set of a person's event ages is transferred to another person's chart), 10,000 permutations, seed 20261218, one-sided p. Threshold with the Bonferroni correction for six tests: p < 0.0083.

Some of these people were in the holdout part of experiment 8, but different rules were tested there, and the results were not examined person by person.

## Limitations

- There are few events, especially about work: this test will not see a weak association. A value of p ≥ 0.0083 means "not confirmed", not "refuted".
- "Minutes not a multiple of 5" does not guarantee precision: the time may have been recorded with a delay. According to experiment 7, a shift of 5 minutes changes the D10 lagna in 0.39 of charts and the D7 lagna in 0.29.
- A negative result is recorded in the same way as a positive one.
