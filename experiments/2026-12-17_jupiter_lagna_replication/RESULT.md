# Experiment 6. Appointments during the transit of Jupiter through the lagna sign: result

*English translation of the Russian original, `RESULT.ru.md`. The Russian text is the record written at the time.*

The calculation was carried out on 17.12.2026 according to `PREREG.md` without deviations. Code: `run.py`.

## Conclusion

The candidate was not confirmed. On the independent sample the difference is small and indistinguishable from chance.

## Result

| Measure | Value |
|---|---|
| People | 403 |
| Appointments | 1,709 |
| Observed proportion | 0.0866 |
| Proportion under permutations | 0.0844 |
| Difference | +0.0022 |
| Standard deviation under permutations | 0.0071 |
| p (one-sided) | 0.3879 |

The threshold p < 0.05 was not passed.

## Three samples side by side

| Sample | Appointments | Observed proportion | Under permutations | Difference |
|---|---|---|---|---|
| Training (experiment 5, the feature was selected here) | 10,356 | 0.0954 | 0.0848 | +0.0106 |
| Holdout (experiment 5) | 4,517 | 0.0928 | 0.0851 | +0.0077 |
| Independent (this experiment) | 1,709 | 0.0866 | 0.0844 | +0.0022 |

The difference decreases from sample to sample. This is how a feature selected for having the largest value among many usually behaves: the first estimate is inflated by the selection.

## How to read this

- As recorded in the protocol, the power of this test was low (30–45%), so the result does not refute the hypothesis but leaves it unconfirmed.
- A difference of +0.0022 with a standard deviation of 0.0071 is compatible both with zero and with a small real association of about 0.008.
- To distinguish these two cases, several times more people with appointments who did not take part in experiments 1–6 are needed. There are no more such people in our database.
