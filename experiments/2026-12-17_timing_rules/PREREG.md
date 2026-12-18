# Experiments 2–4. Nine rules of the tradition on the timing of career, marriage and the birth of children

*English translation of the Russian original, `PREREG.ru.md`. The Russian text is the record written at the time.*

Written on 17.12.2026, before the calculation. Up to this point only the number of people and events had been counted.

## Where the rules come from

The list was compiled according to the Parashara tradition and checked against the answers of Gemini and ChatGPT (17.12.2026). The agreement of the models shows that the list reflects the tradition, and says nothing about whether it is true.

## General definitions

- Houses by signs from the lagna (ascendant). The sign lords are the classical ones; Rahu and Ketu do not rule signs.
- Vimshottari from the Moon, year of 365.25 days. The mahadasha lord (MD) and the antardasha lord (AD) on the day of the event are tested separately.
- Transit: the sign in which the graha is placed on the day of the event (sidereal, Lahiri).
- Influence of Jupiter on a sign: it is placed in it or aspects it (the 5th, 7th, 9th sign from Jupiter). Influence of Saturn: it is placed in the sign or aspects it (the 3rd, 7th, 10th sign from Saturn).
- Double transit on house H: both Jupiter and Saturn influence the sign of house H or the sign where the lord of house H is placed (each graha may influence either of these two targets).
- Dashamsha D10: the sign is divided into 10 parts of 3° each; for odd signs the count is from the sign itself, for even signs from the 9th from it. Saptamsha D7: 7 parts; for odd signs the count is from the sign itself, for even signs from the 7th from it.

## Variants

| Code | Domain and event | Hit |
|---|---|---|
| C1-MD, C1-AD | Career: appointment | The MD (or AD) lord rules the 10th house or is placed in the 10th house |
| C2 | Career: appointment | Double transit on the 10th house |
| C3-MD, C3-AD | Career: appointment | The MD (or AD) lord rules the 10th sign from the D10 lagna |
| M1-MD, M1-AD | Marriage: entering into marriage | The MD (or AD) lord rules the 7th house or is placed in the 7th house |
| M2 | Marriage: entering into marriage | Double transit on the 7th house |
| M3 | Marriage: entering into marriage | Jupiter transiting the sign of the lord of the 7th house or in trine to it (the 5th or 9th sign) |
| B1-MD, B1-AD | Children: birth of a child | The MD (or AD) lord rules the 5th house, is placed in the 5th house, or is Jupiter |
| B2 | Children: birth of a child | Double transit on the 5th house |
| B3-MD, B3-AD | Children: birth of a child | The MD (or AD) lord rules the D7 lagna or the 5th sign from it |

In total 14 variants: 5 for career, 4 for marriage, 5 for children.

## Data

People: Open Gauquelin Database records with a Gauquelin or Müller series number, with known Universal Time and coordinates not flagged as doubtful, unambiguously matched to Wikidata. The caveat on the reliability of the time is the same as in experiment 1.

Events with day precision, after birth, without repeated dates for one person:

| Event | Wikipedia (type) | Wikidata |
|---|---|---|
| Appointment | appointment | taking office |
| Entering into marriage | marriage | start of marriage |
| Birth of a child | child_birth | date of birth of the child |

Wikipedia events where the year is taken from a neighbouring sentence are not used.

Number of people and events, counted before the file was written:

| Event | Training part | Holdout part |
|---|---|---|
| Appointment | 2,012 people, 10,356 events | 875 people, 4,517 events |
| Entering into marriage | 887 people, 1,118 events | 407 people, 501 events |
| Birth of a child | 985 people, 1,479 events | 452 people, 704 events |

## Control

Permutation test, 5,000 permutations, seed 20261217. The set of event ages of one person is transferred as a whole to the chart of another person; the date of an event is then equal to "birth of the chart's owner plus age". In this way the charts, the event ages and the dependence among the events of one person are preserved.

Statistic: the proportion of events with a hit. The p-value is one-sided (the rule predicts more hits).

## Testing procedure

1. On the training part all 14 variants are calculated.
2. In each domain the variant with the smallest p goes to the holdout part. Three tests in total, threshold with the Bonferroni correction: p < 0.0167.
3. A rule is considered confirmed only if it passed the threshold on the holdout part. The test on the holdout part is done once.

## Limitations

- The D10 and D7 lagna changes every few minutes of birth time; with an inaccurate time variants C3 and B3 lose their force.
- Appointments are found mainly among politicians and military personnel.
- A negative result is recorded in `RESULT.md` in the same way as a positive one.
