# Experiments 2–4. Nine rules of the tradition: result

*English translation of the Russian original, `RESULT.ru.md`. The Russian text is the record written at the time.*

The calculation was carried out on 17.12.2026 according to `PREREG.md` without deviations. Code: `run.py`, shared module `../engine.py`.

## Conclusion

No rule was confirmed. In no domain does the proportion of events with a hit differ from the proportion with shuffled charts.

## Training part (5,000 permutations)

| Variant | People | Events | Observed proportion | Under permutations | Difference | p |
|---|---|---|---|---|---|---|
| C1-MD | 2012 | 10356 | 0.1967 | 0.1887 | +0.0080 | 0.1420 |
| C1-AD | 2012 | 10356 | 0.1987 | 0.1921 | +0.0066 | 0.0926 |
| C2 | 2012 | 10356 | 0.3074 | 0.3139 | −0.0065 | 0.8892 |
| C3-MD | 2012 | 10356 | 0.1110 | 0.1220 | −0.0110 | 0.9614 |
| C3-AD | 2012 | 10356 | 0.1202 | 0.1224 | −0.0022 | 0.7263 |
| M1-MD | 887 | 1118 | 0.1905 | 0.1920 | −0.0015 | 0.5723 |
| M1-AD | 887 | 1118 | 0.2004 | 0.1971 | +0.0033 | 0.4009 |
| M2 | 887 | 1118 | 0.3059 | 0.3179 | −0.0120 | 0.8112 |
| M3 | 887 | 1118 | 0.2308 | 0.2485 | −0.0177 | 0.9236 |
| B1-MD | 985 | 1479 | 0.3137 | 0.3220 | −0.0083 | 0.7726 |
| B1-AD | 985 | 1479 | 0.2982 | 0.2904 | +0.0078 | 0.2539 |
| B2 | 985 | 1479 | 0.2819 | 0.3131 | −0.0312 | 0.9966 |
| B3-MD | 985 | 1479 | 0.2306 | 0.2255 | +0.0051 | 0.3273 |
| B3-AD | 985 | 1479 | 0.2508 | 0.2460 | +0.0048 | 0.3369 |

The variants with the smallest p in each domain went to the holdout part: C1-AD, M1-AD, B1-AD.

## Holdout part (5,000 permutations, one test, threshold p < 0.0167)

| Variant | People | Events | Observed proportion | Under permutations | Difference | p |
|---|---|---|---|---|---|---|
| C1-AD | 875 | 4517 | 0.1999 | 0.2015 | −0.0016 | 0.5893 |
| M1-AD | 407 | 501 | 0.2036 | 0.1890 | +0.0146 | 0.2096 |
| B1-AD | 452 | 704 | 0.2798 | 0.2800 | −0.0001 | 0.5131 |

No variant passed the threshold.

## Remarks

- The double transit (C2, M2, B2) occurs on approximately 31% of days with someone else's chart as well, that is, it is not a rare condition. The events falling on it are not more numerous, and in two domains out of three are fewer, than under permutations.
- Check of the calculation: for M3 (Jupiter in one of three signs out of twelve) the proportion under permutations is 0.2485, the expected one 0.25.
- Not tested: strength of the grahas, yogas, aspects on houses in the rules about periods, upapada lagna, counting from the Moon, pratyantardasha.

## Addendum after experiment 7 (17.12.2026)

Experiment 7 showed that the birth time is rounded to the hour in 0.68 of the records and that the D10 and D7 lagna is erroneous for more than half of the people. Therefore variants C3 and B3 could not be tested on these data: their result should be regarded as absent, not negative. The remaining variants stay valid.
