# Experiment 20. Positive control, birth month of athletes: result

*English translation of the Russian original, `RESULT.ru.md`. The Russian text is the record written at the time.*

The calculation was carried out on 18.12.2026 according to `PREREG.md` without deviations. Code: `run.py`. 10,000 permutations.

## Conclusion

The positive control in the form in which it was written down was not confirmed. Neither test passed the threshold p < 0.025.

## Table

| Test | People | Observed proportion | Under permutations | Difference | Std. deviation | p |
|---|---|---|---|---|---|---|
| C1. Footballers from 1960 onward, January–March | 778 | 0.2416 | 0.2424 | −0.0008 | 0.0147 | 0.5338 |
| C2. Hockey players from 1960 onward, January–March | 175 | 0.2971 | 0.2449 | +0.0522 | 0.0318 | 0.0609 |
| Descriptive: footballers before 1960, January–March | 790 | 0.2975 | 0.2541 | +0.0434 | 0.0154 | 0.0040 |
| Descriptive: baseball players from 1960 onward, August–October | 309 | 0.2783 | 0.2486 | +0.0297 | 0.0241 | 0.1224 |
| Descriptive: all athletes from 1960 onward, January–March | 4281 | 0.2551 | 0.2467 | +0.0083 | 0.0056 | 0.0658 |

Proportions by quarter, born from 1960 onward:

| Group | January–March | April–June | July–September | October–December |
|---|---|---|---|---|
| Footballers | 0.2416 | 0.2776 | 0.2751 | 0.2057 |
| People outside sport | 0.2447 | 0.2640 | 0.2490 | 0.2422 |

## How to read this

- **The main test did not pass.** Among footballers born from 1960 onward, the proportion born in January–March is the same as among the others.
- **Hockey players, baseball players and all athletes** gave a difference in the expected direction, but within the range of chance. The groups are small: 175 and 309 people.
- **Footballers before 1960** gave a noticeable excess of January–March (p = 0.0040). I did not expect this and had written it down as a descriptive row, so this is not a confirmation.
- **The last quarter among footballers.** The proportion born in October–December is 0.2057 against 0.2422. Such a pattern is possible with a mixture of countries with different cutoff dates, but this explanation was thought up after the result.

## What this means for the other experiments

The experiment did not show that the database finds the known date-of-birth effect in the form in which I wrote it down. There may be several reasons: a mixture of countries with different cutoff dates, small groups, the selection of celebrities into the database. Which of them is correct cannot be said from these data.

Experiment 13 remains the check of the calculation method: the effect was found in Gauquelin's series, and not in independent people.
