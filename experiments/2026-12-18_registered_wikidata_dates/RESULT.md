# Experiment 24. Twelve date-only rules on Wikidata people

*English translation of the Russian original, `RESULT.ru.md`. The Russian text is the record written at the time.*

Registration: osf.io/mnqpv (DOI 10.17605/OSF.IO/MNQPV), public since 18.12.2026; checked on the registry page before the run.
Script `run.py`, SHA-256 3ed3e7d0…90e3, identical to the registered one; run once after the record was published. Log: `run.log`.

Permutations: 10,000 per test, and another 10,000 within 20-year birth cohorts. Threshold p < 0.00417 (0.05/12).

| Test | People | Events | Observed | Expected | Difference | 95% interval | Ratio | p | Within cohorts: p | Outcome |
|---|---|---|---|---|---|---|---|---|---|---|
| W1 death: personal year 9 | 1,854,883 | 1,854,883 | 0.1109 | 0.1111 | −0.0002 | −0.0006 … +0.0003 | 0.998 | 0.8003 | 0.7896 | not confirmed |
| W2 marriage: personal year 2 or 6 | 156,283 | 175,593 | 0.2211 | 0.2222 | −0.0011 | −0.0031 … +0.0008 | 0.995 | 0.8683 | 0.8710 | not confirmed |
| W3 childbirth: personal year 3 or 6 | 245,139 | 467,503 | 0.2230 | 0.2222 | +0.0008 | −0.0003 … +0.0019 | 1.004 | 0.0822 | 0.0864 | not confirmed |
| W4 marriage: year branch in six-harmony with day branch | 104,051 | 113,445 | 0.0842 | 0.0834 | +0.0009 | −0.0008 … +0.0025 | 1.010 | 0.1520 | 0.1503 | not confirmed |
| W5 death: year branch clashes with day branch | 1,707,327 | 1,707,327 | 0.0829 | 0.0833 | −0.0004 | −0.0008 … −0.0000 | 0.995 | 0.9784 | 0.9783 | not confirmed |
| W6 marriage: nine palaces, palace 4 or 7 | 104,051 | 113,445 | 0.2189 | 0.2176 | +0.0013 | −0.0003 … +0.0028 | 1.006 | 0.0531 | 0.0487 | not confirmed |
| W7 death: nine palaces, palace 1 or 5 | 1,707,327 | 1,707,327 | 0.2226 | 0.2225 | +0.0001 | −0.0003 … +0.0005 | 1.001 | 0.2947 | 0.2977 | not confirmed |
| W8 award: nine palaces, palace 9 | 64,908 | 98,322 | 0.1092 | 0.1091 | +0.0001 | −0.0011 … +0.0013 | 1.001 | 0.4392 | 0.4332 | not confirmed |
| W9 death: Sade Sati | 151,539 | 151,539 | 0.2491 | 0.2500 | −0.0009 | −0.0031 … +0.0013 | 0.996 | 0.7921 | 0.2634 | not confirmed |
| W10 death: Saturn in hard aspect to natal Sun | 1,707,327 | 1,707,327 | 0.1113 | 0.1111 | +0.0002 | −0.0003 … +0.0007 | 1.002 | 0.2222 | 0.2149 | not confirmed |
| W11 marriage: Jupiter within 8 deg of natal Venus | 104,051 | 113,445 | 0.0443 | 0.0445 | −0.0002 | −0.0014 … +0.0010 | 0.996 | 0.6294 | 0.6112 | not confirmed |
| W12 award: Jupiter within 8 deg of natal Sun | 64,908 | 98,322 | 0.0448 | 0.0446 | +0.0002 | −0.0011 … +0.0016 | 1.005 | 0.3779 | 0.3996 | not confirmed |

## Conclusion under the rule written down in advance

None of the twelve rules passed its threshold. The smallest p was 0.0531, W6 (nine palaces, marriage).
The analysis within cohorts never disagreed with the main one: no p-value fell on the other side of the threshold.

All differences are below 0.0013 in absolute value. For deaths (about 1.7 to 1.9 million events) the intervals exclude effects larger than 0.05 to 0.07 percentage points.

For W5 (death in a year whose branch clashes with the day branch) the interval lies just below zero, −0.0008 to −0.0000, a p-value of about 0.02 in the opposite direction. This direction is the reverse of the rule; the case was not foreseen, so it is reported as a description only.

For W9 (Sade Sati) the expected share within cohorts was 0.2484 against 0.2500 in the main analysis; both p-values are far from the threshold (0.79 and 0.26).
