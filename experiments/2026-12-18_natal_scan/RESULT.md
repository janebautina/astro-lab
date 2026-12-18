# Experiment 12. Link between the birth chart and what a person became: result

*English translation of the Russian original, `RESULT.ru.md`. The Russian text is the record written at the time.*

The calculation was carried out on 18.12.2026 according to `PREREG.md` without deviations. Code: `natal.py`, `run.py`. All 22,080 values of the training part: `train_all.json`.

## Conclusion

No regularities were found. None of the twenty strongest links of the training part was repeated on the holdout part.

## Training part (42,379 people, 184 groups, 22,080 tests, 500 permutations)

| Indicator | Observed | Expected with no link at all |
|---|---|---|
| Tests with \|z\| > 2 | 949 | 1,004.6 |
| Tests with \|z\| > 3 | 67 | 59.6 |
| Tests with \|z\| > 4 | 2 | 1.4 |
| Largest \|z\| | 5.09 | about 4 |

## Holdout part (17,722 people, 5,000 permutations, threshold p < 0.0025)

| Group | Feature | z on training | People | Observed | Expected | p |
|---|---|---|---|---|---|---|
| Vocation : Sports : Basketball | Saturn in house 6 | +5.09 | 137 | 12 | 10.5 | 0.3593 |
| Vocation : Politics : Public office | lagna in sign 10 | +4.07 | 1105 | 61 | 70.0 | 0.8858 |
| Personal : Misc. | Mercury in house 11 | +3.89 | 171 | 16 | 15.9 | 0.5383 |
| Personal : Misc. : Changed name | Mercury in house 11 | +3.86 | 164 | 14 | 14.7 | 0.6427 |
| Family : Relationship : Number of Marriages | Saturn in house 1 | +3.66 | 1202 | 87 | 101.9 | 0.9510 |
| Vocation : Sports : Soccer (Eur.Football) | Mercury in house 7 | +3.60 | 454 | 34 | 30.0 | 0.2130 |
| Vocation : Entertain/Music | Jupiter in house 4 | +3.51 | 2304 | 202 | 194.6 | 0.2973 |
| Notable : Book Collection : Profiles Of Women | Jupiter in house 4 | +3.49 | 308 | 19 | 23.3 | 0.8544 |
| Vocation : Writers : Textbook/ Non-fiction | Mars in house 10 | -3.47 | 1060 | 95 | 89.7 | 0.7379 |
| Vocation : Writers | Mercury in house 10 | +3.45 | 3956 | 330 | 332.7 | 0.5821 |
| Vocation : Entertainment : Child performer | Moon in house 7 | +3.40 | 213 | 14 | 18.6 | 0.9102 |
| Vocation : Engineer | Mars in house 8 | +3.40 | 243 | 15 | 19.3 | 0.8858 |
| Vocation : Military : Combat | Jupiter in house 1 | +3.39 | 213 | 12 | 18.9 | 0.9730 |
| Lifestyle : Financial : Philanthropist | Moon in house 11 | -3.39 | 158 | 17 | 14.2 | 0.8194 |
| Vocation : Entertainment : TV series/ Soap star | lagna in sign 4 | +3.39 | 606 | 60 | 61.3 | 0.5883 |
| Notable : Awards : Olympics | Venus in house 6 | +3.39 | 377 | 30 | 27.6 | 0.3375 |
| Vocation : Writers : Columnist/ journalist | Mercury in house 10 | +3.32 | 782 | 61 | 67.6 | 0.8538 |
| Vocation : Politics : Activist/ social | lagna in sign 7 | -3.32 | 299 | 33 | 31.0 | 0.6937 |
| Vocation : Entertain/Music : Group/ Duo | lagna in sign 11 | +3.27 | 469 | 13 | 24.3 | 0.9954 |
| Family : Relationship | Saturn in house 1 | +3.26 | 2426 | 186 | 207.1 | 0.9428 |

No link passed the threshold. The smallest p is 0.2130. For 15 links out of 20 the deviation on the holdout part points in the opposite direction.

## Mars for athletes (Gauquelin's claim)

Group "Vocation : Sports", training part, 6,424 people.

| Feature | Observed | Expected | z |
|---|---|---|---|
| Mars in the 12th house (after rising) | 583 | 571.8 | +0.50 |
| Mars in the 9th house (after culmination) | 535 | 546.3 | −0.54 |
| Mars in the 1st house | 561 | 564.4 | −0.15 |
| Mars in the 10th house | 556 | 559.4 | −0.15 |

There is no excess. Caveat: Gauquelin divided the diurnal circle of Mars into 12 or 36 sectors by the times of rising and setting, whereas here the houses are by signs from the lagna. These are close but not identical divisions, so this calculation is not an exact replication of his experiment.

## How to read this

- The strongest link of the training part (basketball players and Saturn in the 6th house, z = 5.09) disappeared on the holdout part: 12 people against an expected 10.5.
- The number of strong deviations in the training part almost coincides with what pure chance gives.
- Only the houses from the lagna and the sign of the lagna were tested. The signs of the grahas, aspects, nakshatras, divisional charts and combinations of two features were not tested.
