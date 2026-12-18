# Pre-registered permutation tests of Vedic astrological timing rules, natal chart features and the Gauquelin sector effect on 85,000 timed births

*Draft, 18 December 2026. Author list and affiliation to be added.*

## Abstract

We tested whether rules of Vedic astrology (Jyotish) and the Gauquelin planetary sector effect predict dated life events or occupation better than chance. Two sources of timed births were used: the Open Gauquelin Database (24,539 records) and a licensed export of Astro-Databank (73,034 public figures, 61,554 with birth times rated AA or A). Life events came from Astro-Databank, Wikidata and Wikipedia; events from Wikipedia were extracted with a language model and spot-checked by hand. Every rule and its hit criterion were written down before computation. Timing rules were tested by reassigning each person's set of event ages to another person's chart; natal features were tested by exchanging birth dates within an occupational group while keeping each person's time of day and place. Fourteen experiments covered the Vimshottari period rules for death, career, marriage and children, the Jupiter–Saturn double transit, divisional charts, Venus periods, Sade Sati, a free scan of 792 timing features, a free scan of 22,080 group-by-feature combinations, and the six classical Gauquelin claims. No rule passed its pre-registered threshold. The Gauquelin Mars effect was reproduced in Gauquelin's own series of sports champions (20.7% in key sectors against 17.1% expected, n = 2,087) and was absent in 7,591 independent athletes (17.1% against 17.5%). One marriage rule showed a pooled excess of 0.8 percentage points with an interval that includes zero.

## 1. Introduction

Astrological traditions make two kinds of testable claims. Timing claims state that a class of event is more likely while a specified planetary period or transit is running. Natal claims state that people of a given kind are born more often under a specified configuration. Earlier controlled work has mostly been negative (Carlson, 1985; Dean and Kelly, 2003). The principal exception in the literature is the claim of Michel Gauquelin that eminent professionals are born more often with a characteristic planet shortly after its rise or upper culmination, most famously Mars for sports champions.

Vedic timing rules have rarely been tested on large samples with a control that respects the age structure of life events. Planetary periods differ in length and people marry, are appointed and die at characteristic ages, so raw frequencies of events by period reflect arithmetic and demography. This study uses permutation controls that hold those factors fixed.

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

### 3.2 Pre-registration

For each experiment a protocol was written before any outcome was computed. It fixed the rule, the hit criterion, the sample, the number of permutations, the random seed, the multiple-testing correction and the threshold. Only counts of people and events were inspected beforehand. Deviations are listed in Section 5.

### 3.3 Controls

**Timing rules.** The statistic is the share of events that fall while the rule's condition holds. The null distribution is obtained by assigning each person's complete set of event ages to another person's chart, so that the event date becomes the new owner's birth date plus the original age. This preserves the set of charts, the ages at events and the dependence among events of one person. Tests are one-sided in the direction the tradition predicts, with 5,000 or 10,000 permutations.

**Natal features.** Within each group, a person's birth date is replaced by that of another member born in the same 20-year interval, while the time of day and the place are kept. This preserves the group's distributions of clock time, season and birth year. Charts under permutation were computed from a daily ephemeris table with linear interpolation and a closed-form ascendant; this reproduced the exact ascendant sign in 3,000 of 3,000 test cases and the planetary sign in 23,996 of 24,000.

### 3.4 Selection and holdout

Where a variant was chosen from several, 30% of people were set aside by a hash of the record key. Variants were compared on the remaining 70%, and only the chosen variant was tested once on the held-out part. Where hypotheses were fixed in advance and nothing was selected, the whole sample was used with a Bonferroni correction.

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

## 5. Deviations from protocol

1. Experiment 8: the first run stopped with an error before printing any result, because some ADB event dates imply ages above 110 years. A rule discarding such events was added and recorded before results were obtained.
2. Experiment 13: the analysis of athletes born before 1950 was added after the main result and is reported as exploratory.
3. Experiment 11: p-values for the three earlier samples were recomputed with a different seed and differ from the original reports in the third decimal place.

## 6. Limitations

- Only simple forms of the rules were tested. Planetary strength, yogas, aspects, counting from the Moon, the third level of periods and combinations of conditions were not.
- Subjects are well-known people, mostly European and American, born in the 19th and 20th centuries. Career events are concentrated among politicians and military officers.
- ADB categories and events were assigned by its editors. Categories are broader than Gauquelin's criterion of eminence.
- The held-out parts were reused for different hypotheses in later experiments; each reuse is stated in the corresponding protocol.
- Money-related events were too few to test (95 day-dated events).
- Reliability ratings for OGDB birth times were assumed from the description of the collection method and were not verified.
- The "independent" Gauquelin sample may still contain records gathered by collectors who followed Gauquelin's method.

## 7. Conclusion

Across fourteen pre-registered experiments on up to 60,101 timed births, no Vedic timing rule, natal house feature or Gauquelin claim predicted life events or occupation above chance at its pre-registered threshold. Samples were large enough to exclude effects of about one percentage point for death and two for marriage. The Gauquelin effect is present in his published series and absent in independent data of larger size.

## Data and code availability

Protocols, code and result files for every experiment are in the project repository under `experiments/`. OGDB, Wikidata and Wikipedia data are openly licensed. The Astro-Databank export was used under a research licence from Astrodienst AG (licence item SADBY1). The licence requires the data to be kept confidential and forbids redistribution, so individual records are not published; it permits research use that reports anonymized statistics, which is all that is reported here.

## References

*Checked against online bibliographic records on 18 December 2026. The full list of co-authors of Benski et al. was not verified against the title page.*

- Benski, C., et al. (1996). *The "Mars Effect": A French Test of Over 1,000 Sports Champions*. With a commentary by J. W. Nienhuys. Amherst, NY: Prometheus Books.
- Carlson, S. (1985). A double-blind test of astrology. *Nature*, 318(6045), 419–425. https://doi.org/10.1038/318419a0
- Dean, G., and Kelly, I. W. (2003). Is astrology relevant to consciousness and psi? *Journal of Consciousness Studies*, 10(6–7), 175–198.
- Gauquelin, M. (1955). *L'influence des astres: étude critique et expérimentale*. Paris: Éditions du Dauphin.
