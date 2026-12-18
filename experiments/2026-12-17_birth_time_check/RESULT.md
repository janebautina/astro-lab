# Experiment 7. Birth time accuracy: result

*English translation of the Russian original, `RESULT.ru.md`. The Russian text is the record written at the time.*

The calculation was carried out on 17.12.2026 according to `PREREG.md` without deviations. Code: `run.py`. People: 10,736.

## Conclusion

Birth time in the database is mostly rounded to the hour. For rules with the lagna (ascendant) sign this is tolerable: roughly every tenth chart is erroneous. For rules with the divisional charts D10 and D7 the data are unusable: more than half of the lagnas are erroneous.

## A. How the minutes are recorded

| Group | Records | :00 | :30 | :15, :45 | Multiple of 5 | Other |
|---|---|---|---|---|---|---|
| Born in the 1700s | 23 | 0.8696 | 0.0870 | 0.0000 | 0.0435 | 0.0000 |
| Born in the 1800s | 3,800 | 0.7832 | 0.1303 | 0.0261 | 0.0342 | 0.0263 |
| Born in the 1900s | 3,816 | 0.5789 | 0.1680 | 0.0849 | 0.1137 | 0.0545 |
| All with civil time | 7,639 | 0.6814 | 0.1490 | 0.0554 | 0.0740 | 0.0403 |
| Universal Time only | 3,097 | 0.1692 | 0.1127 | 0.0852 | 0.2002 | 0.4327 |

With accurate recording, 0.017 of the records would fall on :00. In fact 0.68 do. For records where only Universal Time is available, the minutes are shifted by the conversion, so the manner of recording cannot be judged from them.

## B. Sensitivity of the chart to a time shift

Proportion of people (for periods: proportion of 14,873 appointments) for whom the feature changed.

| Shift, min | Lagna sign | D10 lagna | D7 lagna | Moon sign | MD lord | AD lord |
|---|---|---|---|---|---|---|
| −60 | 0.5059 | 0.9509 | 1.0000 | 0.0197 | 0.0419 | 0.3428 |
| −30 | 0.2575 | 0.9775 | 1.0000 | 0.0097 | 0.0204 | 0.1856 |
| −15 | 0.1284 | 0.9302 | 0.7755 | 0.0047 | 0.0108 | 0.0966 |
| −5 | 0.0401 | 0.3899 | 0.2853 | 0.0013 | 0.0037 | 0.0354 |
| +5 | 0.0392 | 0.3981 | 0.2948 | 0.0015 | 0.0032 | 0.0282 |
| +15 | 0.1239 | 0.9259 | 0.7736 | 0.0053 | 0.0100 | 0.0872 |
| +30 | 0.2469 | 0.9780 | 1.0000 | 0.0098 | 0.0197 | 0.1742 |
| +60 | 0.4966 | 0.9506 | 1.0000 | 0.0193 | 0.0401 | 0.3335 |

Check of the calculation: at zero shift the lagna sign matched the stored one for all 10,736 people.

## C. Expected proportion of erroneous charts from rounding alone

People with civil time: 7,639; their appointments: 8,699.

| Lagna sign | D10 lagna | D7 lagna | Moon sign | MD lord | AD lord |
|---|---|---|---|---|---|
| 0.1018 | 0.6318 | 0.5572 | 0.0034 | 0.0085 | 0.0769 |

This is a lower bound: delay in recording and witness errors are not included in it.

## D. Feature families of experiment 5 (descriptive)

| Group | Tests | \|z\| > 2 | Proportion | Largest \|z\| |
|---|---|---|---|---|
| Do not depend on the lagna | 288 | 11 | 0.0382 | 2.91 |
| Depend on the lagna | 504 | 36 | 0.0714 | 3.98 |

With no association at all, a proportion of 0.0455 is expected. For the features with the lagna the proportion is higher, but the tests within families are dependent, and the five strongest of them did not pass the threshold on the holdout part. No conclusion about significance follows from this.

## What this means for experiments 1–6

| Rules | Proportion of erroneous charts (lower bound) | Conclusion |
|---|---|---|
| With the lagna sign and houses (experiment 1; C1, C2, M1, M2, M3, B1, B2; experiments 5 and 6) | 0.10 for the lagna, 0.08 for the antardasha | A real association would have been weakened but not erased. The negative results remain valid. |
| With the D10 and D7 lagna (C3, B3) | 0.63 and 0.56 | Could not be tested on these data. The result for C3 and B3 is to be regarded not as negative but as absent. |
| From the Moon and the Sun (part of experiment 5) | 0.003 | Do not depend on time accuracy. No association found. |
