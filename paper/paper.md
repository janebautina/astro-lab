# Pre-registered permutation tests of Vedic and Western astrology, the Gauquelin sector effect, Chinese Four Pillars, Nine Star Ki and numerology on 85,000 timed births

**Evgeniya Bautina**

*Draft, 18 December 2026.*

## Abstract

We tested whether six divinatory systems predict dated life events or occupation better than chance: Vedic astrology (Jyotish), Western astrology, the Gauquelin planetary sector effect, the Chinese Four Pillars (BaZi), Nine Star Ki and Pythagorean numerology. Two sources of timed births were used: the Open Gauquelin Database (24,539 records) and a licensed export of Astro-Databank (73,034 public figures, 61,554 with birth times rated AA or A). Life events came from Astro-Databank, Wikidata and Wikipedia; events from Wikipedia were extracted with a language model and spot-checked by hand. Every rule and its hit criterion were written down before computation. Timing rules were tested by reassigning each person's set of event ages to another person's chart; natal features were tested by exchanging birth dates within an occupational group. Nineteen experiments covered the Vimshottari period rules for death, career, marriage and children, the Jupiter–Saturn double transit, divisional charts, Venus periods, Sade Sati, a free scan of 792 timing features, a free scan of 22,080 group-by-feature combinations, the six classical Gauquelin claims, BaZi annual and ten-year luck pillars, the numerological personal year and life path number, the Nine Star Ki yearly palace, and Western transits of Jupiter and Saturn, angular houses and Sun-sign elements. No rule passed its pre-registered threshold. The Gauquelin Mars effect was reproduced in Gauquelin's own series of sports champions (20.7% in key sectors against 17.1% expected, n = 2,087) and was absent in 7,591 independent athletes (17.1% against 17.5%). This reproduction serves as the validation of the method: the same calculation and control detect the effect where it was originally reported and find none in independent data. Samples were large enough to exclude effects of about one percentage point for death and two for marriage.

## 1. Introduction

Astrological traditions make two kinds of testable claims. Timing claims state that a class of event is more likely while a specified planetary period or transit is running. Natal claims state that people of a given kind are born more often under a specified configuration. Earlier controlled work has mostly been negative (Carlson, 1985; Dean and Kelly, 2003). The principal exception in the literature is the claim of Michel Gauquelin that eminent professionals are born more often with a characteristic planet shortly after its rise or upper culmination, most famously Mars for sports champions.

Vedic timing rules have rarely been tested on large samples with a control that respects the age structure of life events. Planetary periods differ in length and people marry, are appointed and die at characteristic ages, so raw frequencies of events by period reflect arithmetic and demography. This study uses permutation controls that hold those factors fixed.

The same data and controls were then applied to other systems that also derive predictions from the birth moment: Western astrology with the tropical zodiac, the Chinese Four Pillars, which use the sexagenary calendar, Nine Star Ki, which uses a nine-year cycle on the Lo Shu square, and Pythagorean numerology, which uses digit sums of the birth date. They serve both as tests in their own right and as a check that the null results for astrology are not peculiar to one tradition.

## 2. Data

### 2.1 Birth records

**Open Gauquelin Database (OGDB).** 24,539 records with a birth time, born 1572–1959, mostly France, Italy, Germany, Belgium and the United States. The database is distributed under open licences. Records were matched to Wikidata by birth date and name; 12,820 received a unique match.

**Astro-Databank (ADB).** Export of 14 December 2026, obtained under a paid research licence: 82,738 entries, of which 73,034 are public figures and 61,554 of those carry a Rodden rating of AA (birth record) or A (from the person or family). Entries for private individuals were not used. 7,719 people were identified as present in both sources by birth date and name; for 6,208 pairs both sources give a local time, and it agrees to the minute in 5,923.

### 2.2 Precision of birth times

In OGDB, 68.1% of civil birth times fall exactly on the hour (1.7% would be expected for exact recording). In the ADB AA/A sample the figure is 36.2%, and 17.3% of times are not multiples of five minutes. Under a rounding-only model for OGDB, the ascendant sign is wrong in 10.2% of charts, the D10 ascendant in 63.2% and the D7 ascendant in 55.7%. Rules that depend on divisional ascendants were therefore treated as untestable on OGDB and were tested separately on ADB records with minute-level times.

### 2.3 Life events

OGDB people: dated events from Wikidata (39,402) and from Wikipedia articles (51,020), the latter extracted by a language model that returned a date, a category and a verbatim supporting quotation. In a manual check of 100 extracted events, 97 were correct, 3 were borderline and none was wrong. ADB people: 104,079 events entered by ADB editors, 64,333 with day precision. Only day-precision events after birth were used; ADB events at ages above 110 years were discarded as date errors.

## 3. Methods

### 3.1 Charts

Positions were computed with the Swiss Ephemeris, Lahiri ayanamsa, true lunar node and whole-sign houses. Vimshottari periods were computed from the Moon's longitude with a 365.25-day year. For 20,000 ADB records the tropical Sun sign and ascendant sign computed here were compared with those published by the source; both agreed in all 20,000.

### 3.2 Four Pillars, Nine Star Ki, numerology and Western astrology

**Four Pillars.** The day pillar is the position of the birth day in the sexagenary cycle, with the day starting at 23:00 local mean solar time. Years start at Lichun (solar longitude 315°) and months at the twelve solar terms at 315° + 30°k. The day master is the element of the day stem. The spouse star is the element the day master controls (men) or the element that controls it (women); the spouse palace is the day branch. Luck pillars proceed from the month pillar, forward for men born in yang years and women born in yin years and backward otherwise; the first begins at an age equal to one year per three days between birth and the next (forward) or previous (backward) solar term, and each lasts ten years. Calendar formulas were checked against known pillars (1 January 2000: day Wu-Wu, month Bing-Zi; February 2024: year Jia-Chen, month Bing-Yin).

**Numerology.** The life path number is the digit sum of the Gregorian birth day, month and year reduced to 1–9. The personal year is the digit sum of the birth day, birth month and the calendar year of the event, reduced to 1–9. Master numbers were not treated separately.

**Nine Star Ki.** The star of a year (starting at Lichun) is 9 for 2000 and decreases by one each year. In a year with star C at the centre, the palace with Lo Shu number p holds star (C + p − 5) mod 9. A person's natal year star therefore stands in the centre in the birth year and advances one palace per year.

**Western astrology.** Tropical longitudes, Placidus ascendant and midheaven. A transit conjunction is a separation within the stated orb; hard aspects are conjunction, square and opposition. House position was taken from the diurnal arc as in the Gauquelin analysis (sectors 34–36 for the 1st house, 7–9 for the 10th).

### 3.3 Pre-registration

For each experiment a protocol was written before any outcome was computed. It fixed the rule, the hit criterion, the sample, the number of permutations, the random seed, the multiple-testing correction and the threshold. Only counts of people and events were inspected beforehand. Deviations are listed in Section 5.

### 3.4 Controls

**Timing rules.** The statistic is the share of events that fall while the rule's condition holds. The null distribution is obtained by assigning each person's complete set of event ages to another person's chart, so that the event date becomes the new owner's birth date plus the original age. This preserves the set of charts, the ages at events and the dependence among events of one person. Tests are one-sided in the direction the tradition predicts, with 5,000 or 10,000 permutations.

**Natal features.** Within each group, a person's birth date is replaced by that of another member born in the same 20-year interval, while the time of day and the place are kept. This preserves the group's distributions of clock time, season and birth year. Charts under permutation were computed from a daily ephemeris table with linear interpolation and a closed-form ascendant; this reproduced the exact ascendant sign in 3,000 of 3,000 test cases and the planetary sign in 23,996 of 24,000.

**Four Pillars and numerology.** Timing rules used the same reassignment of event ages; for luck pillars the reassignment was restricted to people of the same sex, because sex determines both the direction of the pillars and the spouse star. For the life path number, each group member kept the birth year and received the day and month of another member of the same group, which preserves the group's distributions of birth year and season.

### 3.5 Selection and holdout

Where a variant was chosen from several, 30% of people were set aside by a hash of the record key. Variants were compared on the remaining 70%, and only the chosen variant was tested once on the held-out part. Where hypotheses were fixed in advance and nothing was selected, the whole sample was used with a Bonferroni correction.

### 3.6 Validation of the method

A series of null results is informative only if the procedure can detect an effect when one is present. Two checks were made. First, the Gauquelin analysis (Section 4.5) was run both on Gauquelin's own published series and on independent people with identical code and control. The effect appears in all five of his series (p from 0.0001 to 0.0089) and in none of the six independent groups, so the calculation and the permutation control are sensitive to an effect of the reported size. Second, an attempt to detect the relative age effect among athletes as a positive control external to astrology was not confirmed as pre-registered (Section 4.10). Validation therefore rests on the first check.

## 4. Results

### 4.1 Vimshottari period rules and transits

Table 1 lists the confirmatory tests. "Observed" and "Expected" are the shares of events meeting the rule in the real data and under permutation.

**Table 1. Confirmatory tests of timing rules.**

| Exp. | Rule | Sample | Events | Observed | Expected | p | Threshold |
|---|---|---|---|---|---|---|---|
| 1 | Death in the major period of a maraka | OGDB holdout | 2,793 | 0.3709 | 0.3669 | 0.3116 | 0.05 |
| 2 | Appointment in the sub-period of the 10th lord or an occupant of the 10th | OGDB holdout | 4,517 | 0.1999 | 0.2015 | 0.5893 | 0.0167 |
| 3 | Marriage in the sub-period of the 7th lord or an occupant of the 7th | OGDB holdout | 501 | 0.2036 | 0.1890 | 0.2096 | 0.0167 |
| 4 | Childbirth in the sub-period of the 5th lord, an occupant of the 5th, or Jupiter | OGDB holdout | 704 | 0.2798 | 0.2800 | 0.5131 | 0.0167 |
| 8 | Death in the sub-period of a maraka | ADB holdout | 7,014 | 0.3564 | 0.3551 | 0.4115 | 0.025 |
| 8 | Marriage in the major period of the 7th lord or an occupant of the 7th | ADB holdout | 1,280 | 0.2125 | 0.1982 | 0.0586 | 0.025 |
| 10 | Marriage in a Venus period, Venus unafflicted | ADB | 2,589 | 0.2858 | 0.2823 | 0.3462 | 0.05 |
| 11 | Marriage in the major period of the 7th lord or an occupant of the 7th | New OGDB people | 899 | 0.2136 | 0.2042 | 0.2049 | 0.05 |
| 14 | Hardship events during Sade Sati | ADB | 6,073 | 0.2597 | 0.2500 | 0.0967 | 0.025 |
| 14 | Death during Sade Sati | ADB | 23,556 | 0.2476 | 0.2497 | 0.7733 | 0.025 |

None passed. The Jupiter–Saturn double transit, evaluated on the training parts, gave differences of −0.0065 for appointments (10,356 events), −0.0120 and −0.0060 for marriages (1,118 and 3,056 events) and −0.0312 for childbirths (1,479 events); the condition holds on about 31% of days under permutation. During Sade Sati, marriages occurred at the expected rate (0.2475 against 0.2478; 4,336 events).

The marriage rule of experiments 8 and 11 was the only one with a consistent sign. Across four independent samples (6,353 marriages) the inverse-variance pooled difference is +0.0076 with standard error 0.0039 (interval −0.0001 to +0.0154). The estimate is slightly inflated because the variant was selected as the best of four in one of the samples.

### 4.2 Divisional charts on minute-precise births

On 10,010 ADB people whose birth minute is not a multiple of five, six fixed rules were tested (threshold 0.0083): major-period or sub-period lord ruling the D9 ascendant or its 7th sign at marriage (914 events; p = 0.0343 and 0.6301), the D7 ascendant or its 5th sign at childbirth (649 events; p = 0.2880 and 0.7447), and the 10th sign from the D10 ascendant at a new job or rise in status (354 events; p = 0.1129 and 0.7255). None passed. With standard deviations of 0.012–0.018, effects below about three percentage points could not have been detected.

### 4.3 Free scan of timing features

On the OGDB training part, 792 combinations of six event types and eleven feature families (period lords by house ruled and house occupied; transits of Jupiter, Saturn and Rahu from the ascendant, Moon and Sun) gave 47 values with |z| > 2 and 3 with |z| > 3, close to chance expectation. The five strongest were tested on the held-out part at a threshold of 0.01; none passed. The best candidate, appointments with Jupiter transiting the ascendant sign, went from +0.0106 (training) to +0.0077 (holdout, p = 0.044) to +0.0022 on 1,709 appointments of people not previously used (p = 0.3879).

### 4.4 Free scan of natal features

For 184 ADB categories with at least 300 members in the training part and 120 chart features (ascendant sign; house of each of nine grahas), 22,080 tests gave 949 values with |z| > 2, 67 with |z| > 3 and 2 with |z| > 4, against 1,004.6, 59.6 and 1.4 expected for independent normal tests. The twenty strongest were tested on 17,722 held-out people at a threshold of 0.0025. None passed (smallest p = 0.2130), and in 15 of 20 the held-out deviation had the opposite sign. The strongest training result, Saturn in the 6th house among basketball players (48 observed, 24.3 expected, z = 5.09), gave 12 observed against 10.5 expected.

### 4.5 Gauquelin sectors

Sectors were computed from the diurnal arc of the body (36 sectors, sector 1 starting at rise, sector 10 at upper culmination). Key sectors were 1–3 and 10–12. The fast calculation agreed with the Swiss Ephemeris sector function in 1,498 of 1,500 cases for Mars.

**Table 2. Share of group members with the planet in key sectors.**

| Claim | Gauquelin series: n | Observed | Expected | p | Independent ADB: n | Observed | Expected | p |
|---|---|---|---|---|---|---|---|---|
| Mars, athletes | 2,087 | 0.2070 | 0.1713 | 0.0001 | 7,591 | 0.1711 | 0.1745 | 0.7871 |
| Mars, military | 3,024 | 0.1915 | 0.1747 | 0.0089 | 3,101 | 0.1835 | 0.1745 | 0.0951 |
| Jupiter, actors (and politicians in the Gauquelin series) | 2,338 | 0.1942 | 0.1671 | 0.0006 | 7,550 | 0.1617 | 0.1670 | 0.8924 |
| Jupiter, politicians | | | | | 7,194 | 0.1640 | 0.1669 | 0.7500 |
| Saturn, scientists (and physicians in the Gauquelin series) | 3,641 | 0.1884 | 0.1645 | 0.0001 | 1,611 | 0.1670 | 0.1667 | 0.4903 |
| Moon, writers | 1,976 | 0.1943 | 0.1673 | 0.0007 | 11,225 | 0.1618 | 0.1671 | 0.9367 |

The independent sample excludes entries collected by Gauquelin and people found in OGDB. The six independent tests were confirmatory (threshold 0.0083); the Gauquelin series were analysed for comparison. Among independent athletes also classed by ADB in the top 5% of their profession (n = 2,060) the share was 0.1626 against 0.1734. In an analysis added after the main result, independent athletes born before 1950 (n = 2,536) gave 0.1763 against 0.1726 (p = 0.3168).

The method therefore detects the effect where Gauquelin reported it and finds none outside his series. The data do not show why his series differ; selection of subjects is the explanation most often proposed in the literature.

### 4.6 Four Pillars

Rules were tested on 52,928 ADB people (52,808 with recorded sex for luck pillars). Six tests per experiment, threshold 0.0083.

**Table 3. Four Pillars: share of events falling in a year or a ten-year luck pillar with the stated relation to the day pillar.**

| Rule | Events | Annual pillar: observed | Expected | p | Luck pillar: observed | Expected | p |
|---|---|---|---|---|---|---|---|
| Marriage, pillar carries the spouse star | 4,336 | 0.3526 | 0.3642 | 0.9494 | 0.3510 | 0.3572 | 0.8645 |
| Marriage, branch combines with the day branch | 4,336 | 0.0879 | 0.0834 | 0.1522 | 0.0833 | 0.0856 | 0.7506 |
| Marriage, branch clashes with the day branch | 4,336 | 0.0846 | 0.0834 | 0.4000 | 0.0754 | 0.0809 | 0.9456 |
| Hardship, branch clashes with the day branch | 6,073 | 0.0879 | 0.0833 | 0.1236 | 0.0824 | 0.0828 | 0.5249 |
| Death, branch clashes with the day branch | 23,556 | 0.0810 | 0.0833 | 0.9007 | 0.0847 | 0.0834 | 0.2308 |
| Hardship or death, stem and branch both clash | 29,579 | 0.0163 | 0.0166 | 0.6863 | 0.0175 | 0.0164 | 0.1124 |

Event counts are those of the annual-pillar experiment; the luck-pillar experiment used 3 to 12 fewer events per row. None of the twelve tests passed.

### 4.7 Numerology

**Table 4. Numerology: personal year at the event and life path number by occupation.**

| Test | n | Observed | Expected | p |
|---|---|---|---|---|
| Marriage in personal year 2 or 6 | 4,322 events | 0.2323 | 0.2222 | 0.0592 |
| Death in personal year 9 | 23,445 events | 0.1129 | 0.1110 | 0.1835 |
| Hardship in personal year 9 | 6,050 events | 0.1096 | 0.1111 | 0.6284 |
| New job or rise in status in personal year 1 or 8 | 1,673 events | 0.2194 | 0.2218 | 0.6040 |
| Prize in personal year 8 | 1,494 events | 0.0897 | 0.1111 | 0.9967 |
| Childbirth in personal year 3 or 6 | 1,695 events | 0.2106 | 0.2224 | 0.8898 |
| Politicians with life path 1 | 8,062 people | 0.1123 | 0.1111 | 0.3710 |
| Actors with life path 3 | 8,596 people | 0.1104 | 0.1111 | 0.5863 |
| Scientists with life path 7 | 2,921 people | 0.1099 | 0.1109 | 0.5799 |
| Business people with life path 8 | 4,778 people | 0.1116 | 0.1110 | 0.4603 |

None of the ten tests passed the threshold of 0.005. Prizes were least frequent in personal year 8, the year numerology associates with recognition. An exploratory scan of 219 categories by nine life path numbers (1,971 combinations) gave 5 values with |z| > 3 against 5.3 expected and 51 with |z| > 2 against 89.7 expected; the shortfall of moderate deviations was not explained. The largest value was |z| = 4.01, which has probability 0.113 of arising by chance among 1,971 tests.

### 4.8 Nine Star Ki

**Table 5. Nine Star Ki: share of events in years when the natal year star stands in the stated palace (52,928 people, threshold 0.01).**

| Test | Events | Observed | Expected | p |
|---|---|---|---|---|
| Marriage, palace 4 or 7 | 4,336 | 0.2184 | 0.2141 | 0.1458 |
| Death, palace 1 or 5 | 23,556 | 0.2215 | 0.2231 | 0.8131 |
| Hardship, palace 1 or 5 | 6,073 | 0.2238 | 0.2284 | 0.8937 |
| New job or rise in status, palace 3 or 6 | 1,685 | 0.2214 | 0.2290 | 0.8842 |
| Prize, palace 9 | 1,498 | 0.1021 | 0.1062 | 0.7949 |

None passed. Because the palace is determined almost entirely by age, the permutation control, which preserves age, tests only whether counting years by this method adds anything beyond age; it does not.

### 4.9 Western astrology

**Table 6. Western astrology (nine confirmatory tests, threshold 0.0056).**

| Test | n | Observed | Expected | p |
|---|---|---|---|---|
| Marriage, transiting Jupiter within 8° of natal Venus or the descendant | 4,336 events | 0.0830 | 0.0866 | 0.8104 |
| Death, transiting Saturn in hard aspect (5°) to natal Sun or Moon | 23,556 events | 0.2122 | 0.2096 | 0.1570 |
| Hardship, same condition | 6,073 events | 0.2085 | 0.2098 | 0.5936 |
| New job or rise in status, transiting Jupiter within 8° of natal midheaven or Sun | 1,685 events | 0.0944 | 0.0862 | 0.1290 |
| Prize, same condition | 1,498 events | 0.0968 | 0.0865 | 0.0973 |
| Athletes, Mars in the 1st or 10th house | 9,047 people | 0.1721 | 0.1723 | 0.5266 |
| Military, Mars in the 1st or 10th house | 3,913 people | 0.1722 | 0.1738 | 0.6104 |
| Politicians, Jupiter in the 1st or 10th house | 8,062 people | 0.1693 | 0.1681 | 0.3905 |
| Scientists, Saturn in the 1st or 10th house | 2,921 people | 0.1630 | 0.1672 | 0.7401 |

None passed. As a descriptive comparison, the share of Sun signs of the element conventionally linked to each group was compared with other people in the database born in the same 20-year intervals: athletes, fire, 0.2502 against 0.2506; military, fire, 0.2453 against 0.2458; actors, fire, 0.2533 against 0.2495; writers, air, 0.2539 against 0.2520; scientists, earth, 0.2544 against 0.2463 (largest z = 1.01). This comparison does not separate astrology from seasonality of births.

### 4.10 Attempted positive control: relative age effect

To check whether the database can reveal a known association between birth date and career, we tested the relative age effect: an excess of births in January–March among professional players of sports with a 1 January youth cut-off. The reference was people outside the sports category born in the same decades (threshold 0.025). Soccer players born from 1960 (n = 778) gave 0.2416 against 0.2424 (p = 0.5338); hockey players born from 1960 (n = 175) gave 0.2971 against 0.2449 (p = 0.0609). The control was therefore not confirmed as pre-registered. Descriptively, soccer players born from 1960 showed a deficit of births in October–December (0.2057 against 0.2422 in the reference), and soccer players born before 1960 an excess in January–March (0.2975 against 0.2541). Cut-off dates differed between countries and over time, and the groups are small; the data do not show which explanation holds. The validation of the method therefore rests on the reproduction of the Gauquelin effect in his own series (Section 4.5).

## 5. Deviations from protocol

1. Experiment 8: the first run stopped with an error before printing any result, because some ADB event dates imply ages above 110 years. A rule discarding such events was added and recorded before results were obtained.
2. Experiment 13: the analysis of athletes born before 1950 was added after the main result and is reported as exploratory.
3. Experiment 11: p-values for the three earlier samples were recomputed with a different seed and differ from the original reports in the third decimal place.
4. Experiment 17: the protocol stated 184 categories for the exploratory scan, a figure taken from the training part of experiment 12. Applied to all people, the 300-member minimum gave 219 categories.

## 6. Limitations

- Only simple forms of the rules were tested. Planetary strength, yogas, aspects, counting from the Moon, the third level of periods and combinations of conditions were not.
- For the Four Pillars, the strength of the day master, the useful element, hidden stems and the hour pillar were not used, and schools differ on when luck pillars begin. For numerology, name numbers and master numbers were not tested, and the personal year was counted from 1 January.
- The Four Pillars tradition developed in East Asia; the subjects here are mostly European and American.
- For Western astrology, progressions, solar returns, natal aspects, house rulers and transits of Uranus, Neptune and Pluto were not tested. For Nine Star Ki only the yearly star was tested, without the sex-dependent Chinese variant.
- Subjects are well-known people, mostly European and American, born in the 19th and 20th centuries. Career events are concentrated among politicians and military officers.
- ADB categories and events were assigned by its editors. Categories are broader than Gauquelin's criterion of eminence.
- The held-out parts were reused for different hypotheses in later experiments; each reuse is stated in the corresponding protocol.
- Money-related events were too few to test (95 day-dated events).
- Reliability ratings for OGDB birth times were assumed from the description of the collection method and were not verified.
- The "independent" Gauquelin sample may still contain records gathered by collectors who followed Gauquelin's method.

## 7. Conclusion

Across nineteen pre-registered experiments on up to 60,101 timed births, no rule of Vedic or Western astrology, no Gauquelin claim, no Four Pillars relation, no Nine Star Ki palace and no numerological rule predicted life events or occupation above chance at its pre-registered threshold. Samples were large enough to exclude effects of about one percentage point for death and two for marriage. The Gauquelin effect is present in his published series and absent in independent data of larger size; because both results come from the same calculation and control, this contrast is also the validation of the method used throughout. Six systems built on different calendars and different arithmetic gave the same result, which is the pattern expected if the birth moment carries no information about the events tested.

## Data and code availability

Protocols, code and result files for every experiment are in the project repository under `experiments/`. OGDB, Wikidata and Wikipedia data are openly licensed. The Astro-Databank export was used under a research licence from Astrodienst AG (licence item SADBY1). The licence requires the data to be kept confidential and forbids redistribution, so individual records are not published; it permits research use that reports anonymized statistics, which is all that is reported here.

## References

*Checked against online bibliographic records on 18 December 2026. The full list of co-authors of Benski et al. was not verified against the title page.*

- Benski, C., et al. (1996). *The "Mars Effect": A French Test of Over 1,000 Sports Champions*. With a commentary by J. W. Nienhuys. Amherst, NY: Prometheus Books.
- Carlson, S. (1985). A double-blind test of astrology. *Nature*, 318(6045), 419–425. https://doi.org/10.1038/318419a0
- Dean, G., and Kelly, I. W. (2003). Is astrology relevant to consciousness and psi? *Journal of Consciousness Studies*, 10(6–7), 175–198.
- Gauquelin, M. (1955). *L'influence des astres: étude critique et expérimentale*. Paris: Éditions du Dauphin.
