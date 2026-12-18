# Experiment 5. Search for patterns in the data

*English translation of the Russian original, `PREREG.ru.md`. The Russian text is the record written at the time.*

Written on 17.12.2026, before the calculation.

## Question

Is there, in our data, an association between the chart and the timing of events that was not specified in advance by the tradition?

## Why a strict procedure is needed

When hundreds of features are scanned, some of them will show an "association" by chance. Therefore the search is carried out only on the training part, and what is found is tested once on the holdout part.

## What is scanned

Six types of events: appointment, award, marriage, birth of a child, misfortune (arrest, sentence, imprisonment, accident, injury, assault), death.

Eleven families of features, each with 12 features (house from 1 to 12):

| No. | Feature of the event |
|---|---|
| 1 | The antardasha lord rules house h |
| 2 | The mahadasha lord rules house h |
| 3 | The antardasha lord is placed in house h |
| 4 | The mahadasha lord is placed in house h |
| 5 | Transiting Jupiter in house h from the lagna |
| 6 | Transiting Saturn in house h from the lagna |
| 7 | Transiting Jupiter in house h from the natal Moon |
| 8 | Transiting Saturn in house h from the natal Moon |
| 9 | Transiting Jupiter in house h from the natal Sun |
| 10 | Transiting Saturn in house h from the natal Sun |
| 11 | Transiting Rahu in house h from the lagna |

In total 6 × 11 × 12 = 792 tests. The definitions of houses, periods and transits are the same as in experiments 2–4.

## Data and control

The people and events are the same as in experiments 1–4 (death: only where there is a single date). The control is the same: transfer of a person's set of event ages to another person's chart.

## Procedure

1. Training part, 2,000 permutations, seed 20261217. For each feature z is calculated: the observed number of events minus the mean under permutations, divided by the standard deviation under permutations.
2. The five features with the largest |z| go to the holdout part.
3. Holdout part, 5,000 permutations, one test of each of the five features. The p-value is one-sided, in the same direction as on the training part. Threshold with the Bonferroni correction: p < 0.01.
4. Only a feature that passed the threshold on the holdout part is considered a pattern.

## What to expect in the absence of an association

Among 792 independent tests with no association at all, the largest |z| is usually about 3. Therefore |z| ≈ 3 on the training part means nothing by itself.

## Limitations

- Death on the training part has already been used in experiment 1 (only for the rule about marakas).
- The features within a family are dependent (an event falls in exactly one house); the tests are not independent.
- A negative result is recorded in `RESULT.md` in the same way as a positive one.
