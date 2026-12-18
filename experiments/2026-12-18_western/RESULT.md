# Experiment 19. Western astrology: result

*English translation of the Russian original, `RESULT.ru.md`. The Russian text is the record written at the time.*

The calculation was carried out on 18.12.2026 according to `PREREG.md` without deviations. Code: `run.py`. 10,000 permutations.

## Conclusion

None of the nine tests passed the threshold p < 0.0056. The smallest p is 0.0973.

## 1. Transits and events

| Test | People | Events | Observed proportion | Under permutations | Difference | Std. deviation | p |
|---|---|---|---|---|---|---|---|
| W1. Marriage: Jupiter at Venus or the descendant | 3729 | 4336 | 0.0830 | 0.0866 | −0.0036 | 0.0042 | 0.8104 |
| W2. Death: Saturn in a hard aspect to the Sun or Moon | 23556 | 23556 | 0.2122 | 0.2096 | +0.0027 | 0.0026 | 0.1570 |
| W3. Hardship events: Saturn in a hard aspect to the Sun or Moon | 3993 | 6073 | 0.2085 | 0.2098 | −0.0014 | 0.0057 | 0.5936 |
| W4. Job and status: Jupiter at the MC or the Sun | 1334 | 1685 | 0.0944 | 0.0862 | +0.0081 | 0.0069 | 0.1290 |
| W5. Prize: Jupiter at the MC or the Sun | 1220 | 1498 | 0.0968 | 0.0865 | +0.0103 | 0.0075 | 0.0973 |

## 2. Houses 1 and 10 in the birth chart

| Test | People | Observed proportion | Under permutations | Difference | Std. deviation | p |
|---|---|---|---|---|---|---|
| H1. Athletes: Mars | 9047 | 0.1721 | 0.1723 | −0.0002 | 0.0039 | 0.5266 |
| H2. Military: Mars | 3913 | 0.1722 | 0.1738 | −0.0016 | 0.0060 | 0.6104 |
| H3. Politicians: Jupiter | 8062 | 0.1693 | 0.1681 | +0.0012 | 0.0041 | 0.3905 |
| H4. Scientists: Saturn | 2921 | 0.1630 | 0.1672 | −0.0043 | 0.0068 | 0.7401 |

## 3. Element of the Sun sign (descriptive)

| Group | Element | People | Observed proportion | Among the other people of the same years | Difference | z |
|---|---|---|---|---|---|---|
| Athletes | fire | 9047 | 0.2502 | 0.2506 | −0.0003 | −0.07 |
| Military | fire | 3913 | 0.2453 | 0.2458 | −0.0005 | −0.07 |
| Actors | fire | 8596 | 0.2533 | 0.2495 | +0.0037 | +0.80 |
| Writers | air | 13308 | 0.2539 | 0.2520 | +0.0019 | +0.51 |
| Scientists | earth | 2921 | 0.2544 | 0.2463 | +0.0080 | +1.01 |

## How to read this

- **Transits of Jupiter to the MC and the Sun** gave an excess in the direction of the tradition both for job (+0.0081) and for prize (+0.0103). Both are within the range of chance; together this is a candidate for testing on other data, not a finding.
- **Marriage and Jupiter at Venus** — the difference is negative.
- **Saturn and death.** With 23,556 deaths the difference is +0.0027 with a standard deviation of 0.0026.
- **Houses 1 and 10.** Mars for athletes: 0.1721 against 0.1723.
- **Sun sign.** For athletes and military the proportion of fire signs coincides with that of the other people to the third digit.

## Limitations

- Not tested: progressions, solar returns, aspects within the chart, house lords, transits of Uranus, Neptune and Pluto.
- The MC and the ascendant depend on the precision of the birth time: an error of 4 minutes shifts them by about one degree.
- The comparison of Sun signs does not separate astrology from the seasonality of births.
