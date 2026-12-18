# Experiment 1. Death in maraka periods: result

*English translation of the Russian original, `RESULT.ru.md`. The Russian text is the record written at the time.*

The calculation was carried out on 17.12.2026 according to `PREREG.md` without deviations. Code: `run.py`.

## Conclusion

The rule was not confirmed. The date of death falls in maraka periods no more often than with shuffled charts.

## Training part (6,360 people, 10,000 permutations)

| Variant | Observed proportion | Mean under permutations | Difference | p |
|---|---|---|---|---|
| V1, the antardasha lord is a maraka | 0.3536 | 0.3567 | −0.0030 | 0.7094 |
| V2, the mahadasha lord is a maraka | 0.3701 | 0.3610 | +0.0091 | 0.0366 |
| V3, both lords are marakas | 0.1506 | 0.1480 | +0.0026 | 0.2693 |

Threshold with the correction for three tests: p < 0.0167. No variant passed it. The smallest p is that of variant V2, and it was the one that went to the holdout part.

## Holdout part (2,793 people, 10,000 permutations, one test)

| Variant | Observed proportion | Mean under permutations | Difference | p |
|---|---|---|---|---|
| V2, the mahadasha lord is a maraka | 0.3709 | 0.3669 | +0.0040 | 0.3116 |

Threshold: p < 0.05. Not passed.

## How to read this

- In approximately 37% of cases a person dies in the mahadasha of a maraka. But almost the same, 36–37%, is obtained with someone else's chart as well: there are several marakas in a chart, and their periods occupy a considerable part of life.
- The difference on the holdout part, 0.4 percentage points, is indistinguishable from chance.
- The value p = 0.0366 on the training part would, without the correction, have looked like a "finding". The holdout part did not reproduce it.

## What does not follow from this

- One definition of marakas was tested. Other definitions (lords of the 8th and 12th houses, counting from the Moon, strength of the grahas) and transits were not tested.
- The birth time is assumed reliable on the basis of the description of the method of Gauquelin and Müller; we have not verified it.
- The sample consists of Europeans and Americans of the 19th–20th centuries, eminent professionals.
