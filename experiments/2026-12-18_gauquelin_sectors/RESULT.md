# Experiment 13. Replication of Gauquelin's experiment: result

*English translation of the Russian original, `RESULT.ru.md`. The Russian text is the record written at the time.*

The calculation was carried out on 18.12.2026 according to `PREREG.md` without deviations. Code: `sectors.py`, `run.py`. 10,000 permutations. The addendum (`addendum.py`) was added after the main result and is marked separately.

## Conclusion

In independent people there is no link: none of the six tests passed the threshold, and in four of the six the difference is negative. In Gauquelin's own original data the same link is clearly visible in all five series. This means that our calculation method finds it where it exists, and that outside his sample it does not replicate.

## 1. Independent sample (52,135 people), key sectors, threshold p < 0.0083

| Test | Body | People | Observed proportion | Under permutations | Difference | Std. deviation | p |
|---|---|---|---|---|---|---|---|
| G1 Athletes (main) | Mars | 7591 | 0.1711 | 0.1745 | −0.0034 | 0.0042 | 0.7871 |
| G2 Military | Mars | 3101 | 0.1835 | 0.1745 | +0.0089 | 0.0067 | 0.0951 |
| G3 Actors | Jupiter | 7550 | 0.1617 | 0.1670 | −0.0053 | 0.0043 | 0.8924 |
| G4 Politicians | Jupiter | 7194 | 0.1640 | 0.1669 | −0.0029 | 0.0044 | 0.7500 |
| G5 Scientists | Saturn | 1611 | 0.1670 | 0.1667 | +0.0003 | 0.0091 | 0.4903 |
| G6 Writers | Moon | 11225 | 0.1618 | 0.1671 | −0.0053 | 0.0035 | 0.9367 |

## 2. Independent sample, extended sectors (descriptive)

| Test | Body | Observed proportion | Under permutations | Difference | p |
|---|---|---|---|---|---|
| G1 Athletes | Mars | 0.2322 | 0.2324 | −0.0002 | 0.5212 |
| G2 Military | Mars | 0.2464 | 0.2315 | +0.0148 | 0.0221 |
| G3 Actors | Jupiter | 0.2172 | 0.2230 | −0.0058 | 0.8887 |
| G4 Politicians | Jupiter | 0.2216 | 0.2227 | −0.0011 | 0.5999 |
| G5 Scientists | Saturn | 0.2278 | 0.2225 | +0.0053 | 0.3105 |
| G6 Writers | Moon | 0.2130 | 0.2228 | −0.0098 | 0.9956 |

## 3. Eminent athletes of the independent sample (2,060 people, descriptive)

| Sectors | Observed proportion | Under permutations | Difference | p |
|---|---|---|---|---|
| Key | 0.1626 | 0.1734 | −0.0108 | 0.9116 |
| Extended | 0.2248 | 0.2307 | −0.0059 | 0.7530 |

## 4. Gauquelin's original data, key sectors (descriptive)

| Series | Body | People | Observed proportion | Under permutations | Difference | Std. deviation | p |
|---|---|---|---|---|---|---|---|
| A1, athletes | Mars | 2087 | 0.2070 | 0.1713 | +0.0357 | 0.0080 | 0.0001 |
| A3, military | Mars | 3024 | 0.1915 | 0.1747 | +0.0167 | 0.0068 | 0.0089 |
| A5, actors and politicians | Jupiter | 2338 | 0.1942 | 0.1671 | +0.0271 | 0.0077 | 0.0006 |
| A2, scientists and physicians | Saturn | 3641 | 0.1884 | 0.1645 | +0.0239 | 0.0061 | 0.0001 |
| A6, writers | Moon | 1976 | 0.1943 | 0.1673 | +0.0270 | 0.0083 | 0.0007 |

The value 0.0001 is the smallest possible with 10,000 permutations.

## 5. Mars for the athletes of the independent sample over 12 sectors

| Sector | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Proportion | 0.0876 | 0.0892 | 0.0879 | 0.0835 | 0.0843 | 0.0798 | 0.0808 | 0.0817 | 0.0771 | 0.0768 | 0.0830 | 0.0884 |

Gauquelin's key sectors are 1 and 4.

## Addendum after the result: people born before 1950

Gauquelin claimed that the link is visible only with natural births. The test was added after the main result; there is no threshold.

| Test | Body | People | Observed proportion | Under permutations | Difference | p |
|---|---|---|---|---|---|---|
| G1 Athletes | Mars | 2536 | 0.1763 | 0.1726 | +0.0037 | 0.3168 |
| G2 Military | Mars | 2902 | 0.1840 | 0.1744 | +0.0096 | 0.0863 |
| G3 Actors | Jupiter | 3747 | 0.1609 | 0.1647 | −0.0038 | 0.7450 |
| G4 Politicians | Jupiter | 5026 | 0.1608 | 0.1661 | −0.0054 | 0.8543 |
| G5 Scientists | Saturn | 1410 | 0.1645 | 0.1688 | −0.0043 | 0.6757 |
| G6 Writers | Moon | 7932 | 0.1655 | 0.1669 | −0.0014 | 0.6313 |

## How to read this

- **The calculation method works.** On Gauquelin's series of athletes the result was 0.207 against 0.171. This agrees with what he reported.
- **Outside his sample there is no link.** For 7,591 independent athletes it is 0.1711 against 0.1745. With a standard deviation of 0.0042, Gauquelin's difference (+0.036) would have given a deviation of more than eight standard deviations.
- **The explanations "the wrong people" and "the wrong births" do not rescue it.** For eminent athletes the difference is negative; for those born before 1950 it is +0.0037 with p = 0.3168.
- **The probable cause is the selection of people into Gauquelin's sample.** Our data do not prove this by themselves: they show only that the link is present in his series and absent outside them. What exactly made his series different cannot be established from these data.
- **Military personnel and Mars** are the only group with an excess in the expected direction (p = 0.0951; with the extended sectors 0.0221). The threshold was not passed.

## Limitations

- The Astro-Databank categories are broader than Gauquelin's "champions".
- Some of the "independent" people may have entered Astro-Databank from collectors who followed in Gauquelin's footsteps; only records with his name in the collector field and people found in his database were excluded.
- For the Moon the fast calculation differs from the exact one by 0.1 sector on average.
