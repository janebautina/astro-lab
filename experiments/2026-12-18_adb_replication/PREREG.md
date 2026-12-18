# Experiment 8. Repeat of the rules on death and marriage on the people of Astro-Databank

*English translation of the Russian original, `PREREG.ru.md`. The Russian text is the record written at the time.*

Written on 18.12.2026, before the calculation. Up to this point only the number of people and events had been counted on the new sample.

## Why

The rules on marakas (experiment 1) and on the timing of marriage (experiment 3) were not confirmed on the Gauquelin database. There the birth time is rounded to the hour in 0.68 of the records (experiment 7). Here the same rules are tested on an independent sample with more accurate time and several times as many events.

## Data

Astro-Databank export of 14.12.2026 (licence SADBY1). The records taken are: a public person; Rodden rating AA or A; birth time, the source's Universal Time and coordinates are present; latitude up to 66°; birth between the years 1600 and 2026; the person is not found in the Gauquelin database (absent from `data/interim/adb_ogdb.csv`), that is, did not take part in experiments 1–7.

Split: 30% to the holdout part by a hash of the record key, as in the database.

Events with day precision, in the Gregorian calendar, after birth:

| Event | Source codes | Training part | Holdout part |
|---|---|---|---|
| Death (only where there is a single date) | "Death, …", "Death by …", "Other Death" | 16,590 people | 7,030 people |
| Entering into marriage | "Relationship : Marriage" | 2,609 people, 3,056 events | 1,120 people, 1,280 events |

## Rules

The definitions of houses, lords, Vimshottari periods, aspects and the double transit are the same as in experiments 1–4.

| Code | Event | Hit |
|---|---|---|
| D-AD | Death | The antardasha lord is a maraka (lord of the 2nd or 7th house, or a graha in the 2nd or 7th house) |
| D-MD | Death | The mahadasha lord is a maraka |
| D-BOTH | Death | Both lords are marakas |
| M1-MD | Marriage | The mahadasha lord rules the 7th house or is placed in it |
| M1-AD | Marriage | The antardasha lord rules the 7th house or is placed in it |
| M2 | Marriage | Double transit of Jupiter and Saturn on the 7th house |
| M3 | Marriage | Jupiter transiting the sign of the lord of the 7th house or in trine to it |

## Control and procedure

1. Permutation test, 5,000 permutations, seed 20261218: a person's set of event ages is transferred to the chart of another person. The p-value is one-sided.
2. On the training part all 7 variants are calculated.
3. In each of the two domains the variant with the smallest p goes to the holdout part. Two tests, threshold with the Bonferroni correction: p < 0.025.
4. A rule is considered confirmed only if it passed the threshold on the holdout part. The test on the holdout part is done once.

## Limitations

- Here too the birth time is rounded to the hour in 0.36 of the records.
- The event dates in the source were entered by editors manually; errors are possible.
- Sample: famous people, mainly Europe and the USA, 19th–20th centuries.
- A negative result is recorded in the same way as a positive one.

## Amendment (18.12.2026, before any result was obtained)

The first run stopped with an error before any numbers were output: for some people the event date gives an age of more than 110 years, and when transferred to someone else's chart the date falls outside the range of the transit table. These are date errors in the source. A rule was added: events at an age of more than 110 years are not used. The numbers of people and events were recalculated after this and are given in `RESULT.md`.
