# Experiment 5. Search for patterns: result

*English translation of the Russian original, `RESULT.ru.md`. The Russian text is the record written at the time.*

The calculation was carried out on 17.12.2026 according to `PREREG.md` without deviations. Code: `run.py`. All 792 values of the training part: `train_all.json`.

## Conclusion

No patterns that passed the test were found. One feature recurred in the same direction on the holdout part but did not pass the threshold.

## Training part (792 tests, 2,000 permutations)

| Measure | Observed | Expected with no association at all |
|---|---|---|
| Features with \|z\| > 2 | 47 | about 36 |
| Features with \|z\| > 3 | 3 | about 2 |
| Largest \|z\| | 3.98 | about 3 |

The expected numbers are calculated for 792 independent tests from the normal distribution; the tests within a family are dependent, so the comparison is approximate.

The ten features with the largest |z|:

| Event | Feature | Events | Observed proportion | Under permutations | z |
|---|---|---|---|---|---|
| Misfortune | The AD lord is placed in the 11th house | 731 | 0.1286 | 0.0854 | +3.98 |
| Appointment | Jupiter transiting the 1st house from the lagna | 10356 | 0.0954 | 0.0848 | +3.55 |
| Misfortune | The AD lord is placed in the 1st house | 731 | 0.0492 | 0.0805 | −3.02 |
| Award | Saturn transiting the 4th house from the lagna | 3328 | 0.0676 | 0.0854 | −2.97 |
| Award | Saturn transiting the 5th house from the lagna | 3328 | 0.0673 | 0.0851 | −2.96 |
| Birth of a child | Jupiter in the 10th house from the Moon | 1479 | 0.0622 | 0.0828 | −2.91 |
| Marriage | Saturn in the 3rd house from the lagna | 1118 | 0.0599 | 0.0837 | −2.88 |
| Award | Saturn in the 10th house from the lagna | 3328 | 0.0986 | 0.0810 | +2.87 |
| Marriage | Rahu in the 8th house from the lagna | 1118 | 0.1064 | 0.0833 | +2.75 |
| Birth of a child | The AD lord is placed in the 1st house | 1479 | 0.1075 | 0.0884 | +2.72 |

## Holdout part (the first five features, 5,000 permutations, threshold p < 0.01)

| Event | Feature | z on the training part | Events | Observed proportion | Under permutations | p |
|---|---|---|---|---|---|---|
| Misfortune | The AD lord is placed in the 11th house | +3.98 | 312 | 0.0641 | 0.0749 | 0.7812 |
| Appointment | Jupiter transiting the 1st house from the lagna | +3.55 | 4517 | 0.0928 | 0.0851 | 0.0440 |
| Misfortune | The AD lord is placed in the 1st house | −3.02 | 312 | 0.0801 | 0.0821 | 0.5007 |
| Award | Saturn transiting the 4th house from the lagna | −2.97 | 1457 | 0.0762 | 0.0852 | 0.1574 |
| Award | Saturn transiting the 5th house from the lagna | −2.96 | 1457 | 0.0796 | 0.0853 | 0.2691 |

No feature passed the threshold.

## What deserves a separate test

The feature "appointment during the transit of Jupiter through the lagna sign" recurred in the same direction: 9.5% of events against 8.5% on the training part and 9.3% against 8.5% on the holdout part. The value p = 0.044 does not pass the threshold of 0.01, so this is not a finding but a candidate. It can be tested honestly only on new data that did not take part in this experiment.

The strongest feature of the training part (misfortunes, z = 3.98) went in the opposite direction on the holdout part. This is an example of what a chance "pattern" looks like.
