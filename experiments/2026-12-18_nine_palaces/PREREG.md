# Experiment 18. The Nine Palaces method: years of good and bad fortune

*English translation of the Russian original, `PREREG.ru.md`. The Russian text is the record written at the time.*

Written on 18.12.2026, before the calculation. The question was asked by the project owner. Up to this point only the formulas had been checked.

## Which method is tested

By "Nine Palaces" is meant here the count based on the Lo Shu square, known as the "nine stars" (jiu gong; in the Japanese tradition, kyusei kigaku, Nine Star Ki). Each person has a star of the year of birth (from 1 to 9). Each year the stars move through the nine palaces, and the palace in which the person's star is found determines the character of the year.

If the owner meant a different method (qi men dun jia or zi wei dou shu), that will be a separate experiment.

## Definitions

- The year begins at lichun (solar longitude 315°).
- Star of the year: the year 2000 is 9, the year 2024 is 3, each following year is one less. Sex is not taken into account (the Japanese count).
- In a year with star C in the centre, the palace with Lo Shu number p is occupied by the star (C + p − 5) mod 9. From this follows the palace of the person's star.
- Consequence: in the year of birth the person's star stands in the centre (palace 5) and each year moves to the next palace. Therefore the palace depends only on the number of years between the year of birth and the year of the event, counting years from lichun.

## Meanings of the palaces according to the tradition

| Palace | Direction | Meaning |
|---|---|---|
| 1 | north, water | lowest point, illnesses, difficulties |
| 5 | centre | instability, a dangerous year |
| 3 | east | beginning, new undertakings |
| 4 | south-east | marriage, trust, completion of agreements |
| 6 | north-west | power, position |
| 7 | west | joy, love, money |
| 9 | south | fame, recognition |

## Tests

| Code | Event | Hit (palace) |
|---|---|---|
| K1 | Marriage | 4 or 7 |
| K2 | Own death | 1 or 5 |
| K3 | Hardship events during life | 1 or 5 |
| K4 | New job, rise in position | 3 or 6 |
| K5 | Prize | 9 |

Five tests, Bonferroni-corrected threshold p < 0.01, p one-sided.

## Data and control

Astro-Databank, the people and events of experiment 14 (52,928 people).

Control: a person's set of event ages is transferred to another person, 10,000 permutations, seed 20261218.

**An important caveat about what this control tests.** The palace is determined almost entirely by age. In the transfer the age is preserved; the only thing that changes is on which side of lichun the birth and the event lie. Therefore the experiment answers the question: does the count of years specifically by the Nine Palaces method matter beyond ordinary age. The claim "all people marry more often at 26 and 35 than at 25 and 27" is not separated by this experiment from the ordinary distribution of age at marriage.

## Descriptive

The proportions of events over all nine palaces and the expected proportions under permutations.
