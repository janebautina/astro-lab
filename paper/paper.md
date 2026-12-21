# No evidence that birth-moment rules predict life events: pre-specified permutation tests of Vedic and Western astrology, Gauquelin sectors, the Chinese Four Pillars and numerology

**Evgeniya Bautina**

PhD student, LIGS University; founder of Alesha AI. ORCID: 0009-0004-3897-2259. Correspondence: support@aleshaai.com

*Manuscript draft, 18 December 2026.*

**Keywords:** astrology; Gauquelin; Mars effect; Jyotish; BaZi; numerology; permutation test; replication; null result

## Abstract

**Background.** Systems that derive predictions from the moment of birth make testable claims about when life events occur and who enters which occupation.

**Methods.** Four studies were preregistered on OSF before computation and run on people never analysed before: Wikidata people with dated deaths, marriages, births of children or awards (up to 1,854,883 per test), people of the Open Gauquelin Database (OGDB) and 5,058 further Astro-Databank (ADB) records. They were preceded by eighteen experiments whose protocols were written before computation but not publicly registered, on 24,539 OGDB births and 61,554 ADB public figures with birth times rated AA or A. Timing rules were tested by reassigning event ages to other people's birth data, natal rules by exchanging birth dates within an occupational group.

**Results.** Of thirty-three preregistered tests, one passed its threshold: awards in numerological personal year 8 (12.4% against 11.1%, p = 0.0045). It did not replicate on 456,977 award years of Wikidata people (11.09% against 11.11%, p = 0.69). A final registered study tested twelve earlier rules that need only a birth date, in numerology, the Four Pillars, Nine Star Ki, Sade Sati and Western transits; none passed (smallest p = 0.053), and in four of the five death tests, with 1.7 to 1.9 million events, the intervals exclude excesses above 0.07 percentage points. In the unregistered experiments none of 58 confirmatory tests passed. Gauquelin's Mars effect appeared in his own series (20.7% against 17.1% expected, n = 2,087) and was absent in 7,591 independent athletes (17.1% against 17.5%). Planted effects of about one percentage point for death were detected by the same procedure.

**Conclusions.** The simple, widely taught forms of these rules did not predict events or occupations above chance. Compound rules and most rules that need an exact birth time were tested only without public registration.

## 1. Introduction

Systems that read a person's life from the moment of birth make two kinds of testable claims. Timing claims state that a class of event is more likely while a specified period or transit is running. Natal claims state that people of a given kind are born more often under a specified configuration.

Controlled tests of Western astrology have mostly been negative. Astrologers could not match charts to personality profiles better than chance (Carlson, 1985); a review of more than forty studies found no reliable performance by astrologers (Dean and Kelly, 2003); date of birth was unrelated to personality and intelligence in two large samples (Hartmann, Reuter and Nyborg, 2006); and Swedish register data showed no effect of astrological compatibility on marriage or divorce (Helgertz and Scott, 2020). A comprehensive review of empirical studies reaches the same conclusion (Dean, Mather, Nias and Smit, 2022). For Indian astrology, 27 astrologers, each given 40 charts drawn from 200, could not distinguish bright from intellectually disabled children better than chance (Narlikar, Kunte, Dabholkar and Ghatpande, 2009).

The principal exception is the claim of Michel Gauquelin (1955) that eminent professionals are born more often with a characteristic planet shortly after its rise or upper culmination, most famously Mars for sports champions. The claim has been disputed for decades. Tests by sceptical committees did not confirm it (Benski et al., 1996; Kurtz, Nienhuys and Sandhu, 1997; Nienhuys, 1997), while its defenders attributed the failures to the selection of athletes (Ertel and Irving, 1996).

Tests of timing rules and of the other systems are fewer. An open, self-published study (L0ad1ing, 2026), not peer reviewed, compared about 75,000 dated events of Astro-Databank people with the same people's dates one to four years earlier or later, and found that Vimshottari and other dashas, transits and the rules of seven classical texts did no better than chance. For numerology, the birth numbers of 806 Nobel laureates did not differ from chance (Genovese, 2017). For Chinese astrology, the best-known positive result concerns belief rather than prediction: Chinese Americans died earlier of diseases that tradition links to their birth year (Phillips, Ruth and Wagner, 1993). We found no controlled test of Four Pillars rules for dated life events in the English-language literature.

Three gaps motivate this study. First, the timing rules of Vedic astrology (Jyotish), which are its main predictive tool, have rarely been tested on large samples, and the one large test used a single database and compared each person only with themselves. Planetary periods differ in length and people marry, are appointed and die at characteristic ages, so raw frequencies of events by period reflect arithmetic and demography; a valid control must hold these fixed. Second, the Gauquelin claim can now be examined on a large body of birth data gathered independently of him. Third, the same data allow parallel tests of other systems that start from the birth moment: Western astrology with the tropical zodiac, the Chinese Four Pillars (BaZi) and Pythagorean numerology.

The study adds four things to earlier work. (1) Events come from sources independent of the birth-data collection: Wikidata and Wikipedia for people of the Open Gauquelin Database, and Wikidata alone for date-only rules, with up to 1,854,883 people per test. (2) The control is between people: birth charts are shuffled among people while each event keeps its date and the age at which it happened. This complements the within-person design of L0ad1ing (2026), because it holds age, period lengths and the calendar of events fixed in a different way. (3) Gauquelin's sector claims are tested on people he did not collect, and the excess is traced to his own subjects within the same database (Section 4.5). (4) Vedic, Western, Four Pillars and numerological rules are tested with one method on the same people, and four studies were registered on OSF before computation, with code and logs public.

## 2. Data

### 2.1 Birth records

**Open Gauquelin Database (OGDB).** 24,539 records with a birth time, born 1572–1963, mostly in France, Italy, Germany, Belgium and the United States (Graff, n.d.). Its maintainer states that, to the extent he is entitled to license them, the downloadable files are under the GPL, FDL and CC BY-SA 4.0 licences, and that some historical sources of the database have no clear licence (T. Graff, personal communication, 20 December 2026). Records were matched to Wikidata by birth date and name; 12,820 received a unique match. The error rate of this matching was not measured.

**Astro-Databank (ADB).** Export of 14 December 2026, used under a paid research licence from Astrodienst AG: 82,738 entries, of which 73,034 are public figures and 61,554 of those carry a Rodden rating of AA (birth record) or A (from the person or family). Entries for private individuals were not used. 7,719 people were identified as present in both sources by birth date and name; for 6,208 pairs both sources give a local time, and it agrees to the minute in 5,923.

After the requirements of each analysis, natal analyses used 60,101 ADB people (valid coordinates, latitude below 60°, birth between 1601 and 2025) and timing analyses used 52,928 people not found in OGDB (valid coordinates, latitude below 66°, birth between 1600 and 2026).

### 2.2 Precision of birth times

Among 7,639 OGDB people with a recorded civil time, a unique Wikidata match and a computed chart, 68.1% of times fall exactly on the hour (1.7% would be expected for exact recording). Among the 61,526 ADB public figures rated AA or A with a time to the minute the figure is 36.2%, and 17.3% of times are not multiples of five minutes. Under a rounding-only model for OGDB, the ascendant sign is wrong in 10.2% of charts, the D10 ascendant in 63.2% and the D7 ascendant in 55.7%, while the Moon sign is wrong in 0.3% and the lord of the major period in 0.9%. Rules that depend on divisional ascendants were therefore treated as untestable on OGDB and were tested separately on ADB records with minute-level times. Rules that depend on the ascendant sign are attenuated by roughly one tenth in OGDB.

### 2.3 Life events

**OGDB people.** Dated events came from Wikidata (39,402 events, 26,329 with day precision) and from Wikipedia articles (51,020 events). The Wikipedia events were extracted by a large language model (Claude Opus 5.5, Anthropic, model identifier claude-opus-5-5, through the Message Batches API), which returned for each event a date, a category and a supporting quotation. The quotation was found in the article text, after removal of reference markers and ignoring differences in spacing and letter case, for 51,163 of 51,213 extracted events (49,896 as an exact string). On a pilot sample of 100 events, each event was compared with its source paragraph by the AI assistant used in this project (see the statement on AI use): 97 were judged correct, 3 doubtful and none wrong. The individual verdicts of this pilot were not saved and cannot be re-examined. This check was not repeated by a human reader and was not repeated on the full extraction.

**ADB people.** 104,079 events entered by ADB editors, 64,333 with day precision.

Only day-precision events after birth were used. ADB events at ages above 110 years were discarded as date errors.

## 3. Methods

### 3.1 Computation of charts

Positions were computed with the Swiss Ephemeris (pyswisseph 2.10.3.2, built-in Moshier ephemeris) in Python 3.11 with NumPy 2.4. Vedic charts used the Lahiri ayanamsa, the true lunar node and whole-sign houses; Vimshottari periods were computed from the Moon's longitude with a 365.25-day year. For the first 20,000 eligible ADB records the tropical Sun sign and ascendant sign computed here agreed with those published by the source in all cases; on all 68,684 public figures with a single published sign, the ascendant agreed in every case and the Sun sign in all but one.

### 3.2 Definitions for the other systems

**Gauquelin sectors.** The diurnal path of a body is divided into 36 sectors, sector 1 starting at rise and sector 10 at upper culmination (centre of the disc, no refraction). Key sectors are 1–3 and 10–12. A fast calculation used in the permutations agreed with the Swiss Ephemeris sector function in 1,498 of 1,500 cases for Mars and Jupiter and 1,500 of 1,500 for Saturn; for the Moon, whose parallax the fast calculation ignores, it agreed in 1,326 of 1,500, with a mean difference of 0.1 sector. Observed and permuted values were computed in the same way.

**Western astrology.** Tropical longitudes, Placidus ascendant and midheaven. A transit conjunction is a separation within the stated orb; hard aspects are conjunction, square and opposition. House position was taken from the diurnal arc as in the Gauquelin analysis (sectors 34–36 for the 1st house, 7–9 for the 10th).

**Four Pillars.** The day pillar is the position of the birth day in the sexagenary cycle, with the day starting at 23:00 local mean solar time. Years start at Lichun (solar longitude 315°) and months at the solar terms at 315° + 30°k. The day master is the element of the day stem. The spouse star is the element the day master controls (men) or the element that controls it (women); the spouse palace is the day branch. Luck pillars proceed from the month pillar, forward for men born in yang years and women born in yin years and backward otherwise; the first begins at an age of one year per three days between birth and the next (forward) or previous (backward) solar term, and each lasts ten years. Calendar formulas were checked against known pillars (1 January 2000: day Wu-Wu, month Bing-Zi; February 2024: year Jia-Chen, month Bing-Yin).

**Numerology.** The life path number is the digit sum of the Gregorian birth day, month and year reduced to 1–9. The personal year is the digit sum of the birth day, birth month and the calendar year of the event, reduced to 1–9. Master numbers were not treated separately.

**Source of the rules.** The rules are the simple forms found in widely used modern textbooks of each tradition. They were selected with the help of AI assistants and were not verified against primary texts, and no practitioner was consulted. Practitioners may hold that these forms misrepresent their practice (see Limitations).

### 3.3 Pre-specification

For each experiment a protocol was written before any outcome was computed. It fixed the rule, the hit criterion, the sample, the number of permutations, the random seed, the multiple-testing correction and the threshold. Only counts of people and events were inspected beforehand. The eighteen protocols cover experiments 1 to 20: experiments 2 to 4 share one protocol, and experiment 20 is the positive control of Section 4.10.

These protocols were not deposited in a public registry and carry no independent time stamp: in the project's version history each protocol was committed together with its result. The claim that they preceded the computation therefore rests on the author's account. Furthermore, the protocols of later experiments were written with knowledge of earlier results on the same people. We accordingly describe the tests as pre-specified and do not claim preregistration in the sense of Nosek, Ebersole, DeHaven and Mellor (2018).

Four follow-up studies (experiments 21 to 24, Section 4.12) were preregistered on OSF on 18 December 2026, before computation, with the analysis script attached and identified by its SHA-256 checksum: osf.io/v4q32 (DOI 10.17605/OSF.IO/V4Q32), osf.io/8bwyt (DOI 10.17605/OSF.IO/8BWYT), osf.io/2gjfq (DOI 10.17605/OSF.IO/2GJFQ) and osf.io/mnqpv (DOI 10.17605/OSF.IO/MNQPV). Experiment 24 repeats, on Wikidata people never analysed in the project, the earlier rules for death, marriage, birth of a child and awards that can be computed from the birth date alone; the career rules were not included. The data already existed and were in the author's possession; before registration only counts of people and events were inspected, and the code was run in full only on people analysed earlier. This cannot be verified by a third party.

**Use of AI in the analysis.** All analysis code and protocols were written by an AI system at the author's direction, and no part of the code was written or independently checked by a human programmer; details and model versions are given under Statements.

### 3.4 Controls

**Timing rules.** The statistic is the share of events that fall while the rule's condition holds. The null distribution is obtained by assigning each person's complete set of event ages to another person's chart, so that the event date becomes the new owner's birth date plus the original age. This preserves the set of charts, the distribution of ages at events and the dependence among events of one person. It does not preserve the joint distribution of birth cohort and age, or of sex and age; for luck pillars, whose direction depends on sex, the reassignment was restricted to people of the same sex, and Section 4.11 reports a check with reassignment restricted to strata of sex and birth period.

**Natal features.** Within each group, a person's birth date is replaced by that of another member born in the same 20-year interval, while the time of day and the place are kept. This preserves the group's distributions of clock time, season and birth year. Charts under permutation were computed from a daily ephemeris table with linear interpolation and a closed-form ascendant; this reproduced the exact ascendant sign in 3,000 of 3,000 test cases and the planetary sign in 23,996 of 24,000.

**Life path number.** Each group member kept the birth year and received the day and month of another member of the same group.

**Permutations and p-values.** Confirmatory tests used 5,000 or 10,000 random permutations; the exploratory scans used 2,000 (timing) and 500 (natal) per cell. P-values are (1 + b)/(1 + m), where b is the number of permutations with a statistic at least as large as observed and m the number of permutations (Phipson and Smyth, 2010); the smallest attainable value with 10,000 permutations is 0.0001. Tests are one-sided in the direction the tradition predicts. Because one-sided tests cannot flag deviations in the opposite direction, Section 4.11 also reports the standardized differences of all tests.

### 3.5 Selection, holdout and multiple testing

Where a variant was chosen from several, 30% of people were set aside by a hash of the record key; variants were compared on the remaining 70% and only the chosen variant was tested once on the held-out part. This applies to experiments 1–5, 8 and 12. Experiments 6 and 11 used people on whom the rule had not been computed before. Experiments 9, 10 and 13–19 tested hypotheses fixed in advance on the whole ADB sample, which includes people who had served as holdout earlier; no untouched holdout was available for them.

Thresholds were Bonferroni-corrected within each experiment, not across the paper. The sum of the thresholds of the 58 confirmatory tests is 0.65, which is the number of tests expected to pass if every null hypothesis were true. The 58 include the single test of experiment 10, which its protocol declared exploratory (deviation 2); without it the sum is 0.60 and no conclusion changes. The same events were tested against several rules (for example, the same 4,336 ADB marriages were used in experiments 15 and 16), so the tests are not independent.

### 3.6 Validation of the method

A series of null results is informative only if the procedure can detect an effect when one is present. Three checks were made, all after the main experiments.

*Planted effects.* For the age-reassignment procedure, an artificial association was introduced into the real data: the dates of a random subset of events that did not fall in Sade Sati were shifted to the nearest date that did, and the test of experiment 14 was repeated (Section 4.11).

*Gauquelin series.* The sector analysis was run with identical code on Gauquelin's published series and on independent people (Section 4.5). In the protocol the analysis of his series was descriptive; its use as a validation was decided afterwards.

*Relative age effect.* An excess of early-year births among professional athletes was tested as a positive control external to astrology (Section 4.10).

## 4. Results

### 4.1 Vedic period rules and transits

**Table 1. Vedic timing rules: share of events meeting the rule.**

| Exp. | Rule | Sample | Events | Observed | Expected | p | Threshold |
|---|---|---|---|---|---|---|---|
| 1 | Death in the major period of a maraka | OGDB holdout | 2,793 | 0.3709 | 0.3669 | 0.3116 | 0.05 |
| 2 | Appointment in the sub-period of the 10th lord or an occupant of the 10th | OGDB holdout | 4,517 | 0.1999 | 0.2015 | 0.5893 | 0.0167 |
| 3 | Marriage in the sub-period of the 7th lord or an occupant of the 7th | OGDB holdout | 501 | 0.2036 | 0.1890 | 0.2096 | 0.0167 |
| 4 | Childbirth in the sub-period of the 5th lord, an occupant of the 5th, or Jupiter | OGDB holdout | 704 | 0.2798 | 0.2800 | 0.5131 | 0.0167 |
| 8 | Death in the sub-period of a maraka | ADB holdout | 7,014 | 0.3564 | 0.3551 | 0.4115 | 0.025 |
| 8 | Marriage in the major period of the 7th lord or an occupant of the 7th | ADB holdout | 1,280 | 0.2125 | 0.1982 | 0.0586 | 0.025 |
| 10 | Marriage in a Venus period, Venus unafflicted (exploratory) | ADB | 2,589 | 0.2858 | 0.2823 | 0.3462 | 0.05 |
| 11 | Marriage in the major period of the 7th lord or an occupant of the 7th | OGDB people not used for this rule | 899 | 0.2136 | 0.2042 | 0.2049 | 0.05 |
| 14 | Hardship events during Sade Sati | ADB | 6,073 | 0.2597 | 0.2500 | 0.0967 | 0.025 |
| 14 | Death during Sade Sati | ADB | 23,556 | 0.2476 | 0.2497 | 0.7733 | 0.025 |

"Expected" is the mean under permutation. None passed. The Jupiter–Saturn double transit, evaluated on the training parts, gave differences of −0.0065 for appointments (10,356 events), −0.0120 and −0.0060 for marriages (1,118 and 3,056 events) and −0.0312 for childbirths (1,479 events); the condition holds on about 31% of days under permutation. During Sade Sati (Saturn in the 12th, 1st or 2nd sign from the natal Moon), marriages occurred at the expected rate (0.2475 against 0.2478; 4,336 events).

**The marriage rule.** The rule of experiments 8 and 11 was the only one with a consistent sign. Over four samples (6,353 marriages) the inverse-variance pooled difference is +0.0076 with standard error 0.0039 (z = 1.93; one-sided p ≈ 0.027; two-sided 95% interval −0.0001 to +0.0154). This pooled value was not a pre-specified test, and it is biased upward: the variant was selected as the best of four on one of the samples, and 407 of the 728 people in the sample of experiment 11 had served as holdout for a closely related variant (sub-period instead of major period) in experiment 3. We regard the rule as unconfirmed. If real, the effect is at most about 1.5 additional marriages per hundred in a period that covers one fifth of life.

### 4.2 Divisional charts on minute-precise births

On 10,010 ADB people whose birth minute is not a multiple of five, six fixed rules were tested (threshold 0.0083): major-period or sub-period lord ruling the D9 ascendant or its 7th sign at marriage (914 events; p = 0.0343 and 0.6301), the D7 ascendant or its 5th sign at childbirth (649 events; p = 0.2880 and 0.7447), and the 10th sign from the D10 ascendant at a new job or rise in status (354 events; p = 0.1129 and 0.7255). None passed. With permutation standard deviations of 0.012–0.018, effects below three to five percentage points could not have been detected.

### 4.3 Exploratory scan of timing features

On the OGDB training part, 792 combinations of six event types and eleven feature families (period lords by house ruled and house occupied; transits of Jupiter, Saturn and Rahu from the ascendant, Moon and Sun) gave 47 values with |z| > 2 against about 36 expected, and 3 with |z| > 3 against about 2. The five strongest were tested on the held-out part at a threshold of 0.01; none passed. The best candidate, appointments with Jupiter transiting the ascendant sign, went from +0.0106 (training) to +0.0077 (holdout, p = 0.044) to +0.0022 on 1,709 appointments of people not previously used (p = 0.3879).

### 4.4 Exploratory scan of natal features

For 184 ADB categories with at least 300 members in the training part and 120 chart features (ascendant sign; house of each of nine grahas), 22,080 tests gave 949 values with |z| > 2, 67 with |z| > 3 and 2 with |z| > 4, against 1,004.6, 59.6 and 1.4 expected for independent normal tests. The z-scores had mean 0.00 and standard deviation 0.99 (Figure 3). The twenty strongest were tested on 17,722 held-out people at a threshold of 0.0025. None passed (smallest p = 0.2130), and in 15 of 20 the held-out deviation had the opposite sign. The strongest training result, Saturn in the 6th house among basketball players (48 observed, 24.3 expected, z = 5.09 from 500 permutations of a skewed count), gave 12 observed against 10.5 expected on the held-out part.

### 4.5 Gauquelin sectors

**Table 2. Share of group members with the planet in key sectors.**

| Claim | Gauquelin series: n | Observed | Expected | p | Independent ADB: n | Observed | Expected | p |
|---|---|---|---|---|---|---|---|---|
| Mars, athletes | 2,087 | 0.2070 | 0.1713 | 0.0001 | 7,591 | 0.1711 | 0.1745 | 0.7871 |
| Mars, military | 3,024 | 0.1915 | 0.1747 | 0.0089 | 3,101 | 0.1835 | 0.1745 | 0.0951 |
| Jupiter, actors (and politicians in the Gauquelin series) | 2,338 | 0.1942 | 0.1671 | 0.0006 | 7,550 | 0.1617 | 0.1670 | 0.8924 |
| Jupiter, politicians | | | | | 7,194 | 0.1640 | 0.1669 | 0.7500 |
| Saturn, scientists (and physicians in the Gauquelin series) | 3,641 | 0.1884 | 0.1645 | 0.0001 | 1,611 | 0.1670 | 0.1667 | 0.4903 |
| Moon, writers | 1,976 | 0.1943 | 0.1673 | 0.0007 | 11,225 | 0.1618 | 0.1671 | 0.9367 |

The independent sample excludes ADB entries collected by Gauquelin and people found in OGDB. The six independent tests were confirmatory (threshold 0.0083); none passed (Figure 2). The Gauquelin series were analysed for comparison without a threshold: all five show an excess, with p between 0.0001 (the smallest attainable value) and 0.0089.

Among independent athletes also classed by ADB in the top 5% of their profession (n = 2,060) the share was 0.1626 against 0.1734. In two analyses added after the main result, independent athletes born before 1950 (n = 2,536) gave 0.1763 against 0.1726 (p = 0.3168), and the 1,456 ADB athletes excluded from the independent sample because they were collected by Gauquelin or matched to OGDB gave 0.1944 against 0.1732 (p = 0.0171).

The last result shows that the excess is visible in ADB's own records and categories when the people are Gauquelin's, and absent when they are not. The data do not show why his series differ. Selection of subjects has been proposed (Nienhuys, 1997) and disputed (Ertel and Irving, 1996).

### 4.6 Four Pillars

**Table 3. Four Pillars: share of events falling in a year or a ten-year luck pillar with the stated relation to the day pillar (threshold 0.0083 in each experiment).**

| Rule | Events | Annual pillar: observed | Expected | p | Luck pillar: observed | Expected | p |
|---|---|---|---|---|---|---|---|
| Marriage, pillar carries the spouse star | 4,336 | 0.3526 | 0.3642 | 0.9494 | 0.3510 | 0.3572 | 0.8645 |
| Marriage, branch combines with the day branch | 4,336 | 0.0879 | 0.0834 | 0.1522 | 0.0833 | 0.0856 | 0.7506 |
| Marriage, branch clashes with the day branch | 4,336 | 0.0846 | 0.0834 | 0.4000 | 0.0754 | 0.0809 | 0.9456 |
| Hardship, branch clashes with the day branch | 6,073 | 0.0879 | 0.0833 | 0.1236 | 0.0824 | 0.0828 | 0.5249 |
| Death, branch clashes with the day branch | 23,556 | 0.0810 | 0.0833 | 0.9007 | 0.0847 | 0.0834 | 0.2308 |
| Hardship or death, stem and branch both clash | 29,579 | 0.0163 | 0.0166 | 0.6863 | 0.0175 | 0.0164 | 0.1124 |

Event counts are those of the annual-pillar experiment (52,928 people). The luck-pillar experiment used the 52,808 people with recorded sex: the same 4,336 marriages, and 3, 5 and 12 fewer events in the last three rows. In the annual-pillar experiment the women and the 120 people without a recorded sex were assigned the women's spouse star. None of the twelve tests passed.

### 4.7 Numerology

**Table 4. Numerology: personal year at the event and life path number by occupation (threshold 0.005).**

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

Timing tests used the 52,635 of 52,928 people for whom a birth date was available in the natal data set. None of the ten tests passed. The largest deviation among the 58 confirmatory tests in either direction is the deficit of prizes in personal year 8 (z = −2.52; the opposite one-sided p would be 0.0033), which is contrary to the numerological claim and unremarkable among 58 tests.

An exploratory scan of 219 categories by nine life path numbers (1,971 cells) gave 5 values with |z| > 3 and 51 with |z| > 2. The number of categories differs from the 184 stated in the protocol (Section 5). To calibrate, the scan was repeated on 20 artificial data sets in which day and month of birth were shuffled among all people born in the same decade: these gave 71 to 125 cells with |z| > 2 (mean 94.8) and 1 to 13 with |z| > 3 (mean 6.2). The real data therefore show fewer moderate deviations than data with no association; we have no explanation for this shortfall. The largest real value, |z| = 4.01, has probability 0.113 of arising among 1,971 independent tests.

### 4.8 Nine Star Ki: not separable from age

We also examined Nine Star Ki, in which a person's natal year star moves through nine palaces of the Lo Shu square, one palace per year, starting from the centre in the birth year. The palace is therefore a function of the number of Lichun years elapsed since birth, that is, of age. The age-preserving control can only detect whether the Lichun year boundary matters beyond age. Five such tests (marriage in palace 4 or 7; death and hardship in palace 1 or 5; new job in palace 3 or 6; prize in palace 9) gave p between 0.1458 and 0.8937 at a threshold of 0.01. Because the system makes the same prediction for everyone of the same age, its central claim cannot be separated from the age distribution of events with these data, and we do not count it among the systems tested. The five tests are included in the supplementary table.

### 4.9 Western astrology

**Table 5. Western astrology (nine confirmatory tests, threshold 0.0056).**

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

### 4.10 Attempted positive control: relative age effect (experiment 20)

The relative age effect is an excess of births shortly after the youth cut-off date among selected athletes (Musch and Grondin, 2001). We tested for an excess of January–March births among professional players of sports with a 1 January cut-off, against people outside the sports category born in the same decades (threshold 0.025). Soccer players born from 1960 (n = 778) gave 0.2416 against 0.2424 (p = 0.5338); ice hockey players born from 1960 (n = 175) gave 0.2971 against 0.2449 (p = 0.0609). The control was not confirmed.

Descriptively, soccer players born from 1960 showed a deficit of births in October–December (0.2057 against 0.2422 in the reference), and soccer players born before 1960 an excess in January–March (0.2975 against 0.2541; p = 0.0040, not a pre-specified test). Cut-off dates differed between countries and over time, the groups are small, and ADB is not a representative sample of athletes; the data do not show which of these explains the failure. The failure means that the sensitivity of the ADB occupational samples to a real, modest birth-date effect has not been demonstrated by an external control.

### 4.11 Overall pattern, sensitivity and robustness

**All confirmatory tests together.** The supplementary table lists the 58 tests of Tables 1–5 and Sections 4.2 and 4.8 with standard deviations and 95% intervals (Figure 1). None passed its threshold. Twenty-six differences were positive and 32 negative. The standardized differences had mean −0.02 and standard deviation 0.98. Six one-sided p-values were below 0.10 (5.8 expected) and five above 0.90; the smallest was 0.0343. The Kolmogorov–Smirnov distance of the p-values from the uniform distribution was 0.08, against a 5% critical value of about 0.18 for independent tests.

**Planted effects.** Table 6 shows the age-reassignment test applied to data with an artificial association. An increase of 1.05 percentage points in the share of deaths during Sade Sati gave z = 2.97, and an increase of 1.50 points for marriages gave z = 2.38.

**Table 6. Test of experiment 14 after planting an artificial effect (2,000 permutations).**

| Event | Events | Share before | Share after | Increase | Expected | z | p |
|---|---|---|---|---|---|---|---|
| Death | 23,556 | 0.2476 | 0.2503 | 0.0027 | 0.2497 | +0.19 | 0.4218 |
| Death | 23,556 | 0.2476 | 0.2530 | 0.0054 | 0.2497 | +1.17 | 0.1189 |
| Death | 23,556 | 0.2476 | 0.2581 | 0.0105 | 0.2497 | +2.97 | 0.0025 |
| Marriage | 4,336 | 0.2475 | 0.2512 | 0.0037 | 0.2480 | +0.52 | 0.3128 |
| Marriage | 4,336 | 0.2475 | 0.2585 | 0.0110 | 0.2479 | +1.74 | 0.0440 |
| Marriage | 4,336 | 0.2475 | 0.2625 | 0.0150 | 0.2479 | +2.38 | 0.0085 |

**Detectable effect sizes.** For a one-sided test at 0.025 with 80% power, the detectable difference is about 2.8 permutation standard deviations: 0.5–0.8 percentage points for death (23,556 events), 1.0–2.0 for marriage (4,336 events), 1.1–2.0 for hardship, 1.8–2.9 for job events, 1.5–2.4 for prizes, 1.0–2.5 for natal features in groups of 1,600–11,000 people, and 3–5 for the divisional-chart rules. These figures ignore attenuation by wrong ascendants, wrong event dates and misclassified events, which makes the true detectable effects larger.

**Stratified reassignment.** Repeating four tests with reassignment restricted to people of the same sex and the same 20-year birth interval changed nothing of substance: hardship in Sade Sati 0.2597 against 0.2505 (p = 0.1128), death in Sade Sati 0.2476 against 0.2499 (p = 0.7900), marriage in a year carrying the spouse star 0.3526 against 0.3653 (p = 0.9620), and death under a hard Saturn aspect 0.2122 against 0.2098 (p = 0.1744).

### 4.12 Preregistered replications

After the eighteen experiments were complete, four follow-up studies were registered on OSF before computation (Section 3.3) and run on records on which the rules concerned had never been computed.

**Experiment 21 (registration osf.io/v4q32).** Five rules that need only the birth date were tested on 15,331 people: 5,058 ADB public figures not used earlier (ratings B, C, DD, X and XX, and AA/A records excluded earlier) and 10,273 OGDB people. The threshold was 0.01. Four rules were not confirmed. One passed its threshold: prizes and awards fell in numerological personal year 8 in 12.38% of cases against 11.11% expected (p = 0.0045; Table 7).

**Table 7. Experiment 21: preregistered replication of five birth-date rules (10,000 permutations, threshold 0.01).**

| Code | Rule | Events or people | Observed | Expected | Difference | 95% interval | p |
|---|---|---|---|---|---|---|---|
| R1 | Marriage, personal year 2 or 6 | 2,680 | 0.2082 | 0.2218 | −0.0136 | −0.0297 to +0.0025 | 0.9531 |
| R2 | Death, personal year 9 | 13,676 | 0.1132 | 0.1111 | +0.0021 | −0.0032 to +0.0074 | 0.2205 |
| R3 | Prize or award, personal year 8 | 5,081 | 0.1238 | 0.1111 | +0.0127 | +0.0033 to +0.0222 | 0.0045 |
| R4 | Death, year branch clashes with day branch | 13,676 | 0.0852 | 0.0834 | +0.0018 | −0.0029 to +0.0065 | 0.2342 |
| R5 | Death, Saturn in hard aspect to natal Sun | 13,676 | 0.1099 | 0.1111 | −0.0012 | −0.0066 to +0.0041 | 0.6720 |

The earlier test of the same rule (Table 4) had given a difference in the opposite direction, 0.0897 against 0.1111 (p = 0.9967, 1,494 events); the rerun of that test with the registered script gave 0.0895 against 0.1115 (p = 0.9930, 1,498 events). The inverse-variance pooled difference of the rerun and the new sample, specified in the registration as a secondary analysis, was +0.0053 (standard error 0.0043, z = +1.24). The pooled differences for the other repeated rules were +0.0007 (marriage), +0.0019 (death in personal year 9) and −0.0013 (branch clash). In the new sample the observed share for awards was 0.1197 in ADB (309 events) and 0.1241 in OGDB (4,772 events). The two samples contradict each other, so the rule was tested once more on a third sample (experiment 23).

**Experiment 22 (registration osf.io/8bwyt).** Fifteen rules were tested on 10,736 OGDB people: Sade Sati, Four Pillars year-branch relations, Western transits, numerological personal years, and life path numbers by occupation. The threshold was 0.0033. None was confirmed; the smallest p-value was 0.1488 (Table 8). The tests of marriage and misfortune rest on about a thousand events each and exclude only differences of several percentage points.

**Table 8. Experiment 22: preregistered tests on Open Gauquelin Database people (10,000 permutations, threshold 0.0033).**

| Code | Rule | Events or people | Observed | Expected | Difference | 95% interval | p |
|---|---|---|---|---|---|---|---|
| G1 | Death, Sade Sati | 9,153 | 0.2489 | 0.2503 | −0.0014 | −0.0103 to +0.0075 | 0.6291 |
| G2 | Misfortune, Sade Sati | 1,043 | 0.2454 | 0.2527 | −0.0072 | −0.0385 to +0.0241 | 0.6824 |
| G3 | Marriage, year branch in harmony with day branch | 1,619 | 0.0852 | 0.0834 | +0.0018 | −0.0119 to +0.0156 | 0.4131 |
| G4 | Misfortune, year branch clashes with day branch | 1,043 | 0.0901 | 0.0837 | +0.0065 | −0.0112 to +0.0241 | 0.2513 |
| G5 | Marriage, Jupiter within 8° of natal Venus or descendant | 1,619 | 0.0939 | 0.0867 | +0.0072 | −0.0068 to +0.0212 | 0.1672 |
| G6 | Misfortune, Saturn in hard aspect to natal Sun or Moon | 1,043 | 0.2186 | 0.2121 | +0.0065 | −0.0191 to +0.0321 | 0.3192 |
| G7 | Appointment, Jupiter within 8° of natal midheaven or Sun | 14,873 | 0.0860 | 0.0871 | −0.0011 | −0.0060 to +0.0038 | 0.6722 |
| G8 | Award, Jupiter within 8° of natal midheaven or Sun | 4,785 | 0.0834 | 0.0868 | −0.0034 | −0.0120 to +0.0052 | 0.7868 |
| G9 | Birth of a child, personal year 3 or 6 | 2,183 | 0.2199 | 0.2226 | −0.0027 | −0.0199 to +0.0145 | 0.6277 |
| G10 | Appointment, personal year 1 or 8 | 14,873 | 0.2259 | 0.2222 | +0.0037 | −0.0031 to +0.0105 | 0.1488 |
| G11 | Misfortune, personal year 9 | 1,043 | 0.0930 | 0.1120 | −0.0190 | −0.0393 to +0.0013 | 0.9721 |
| C1 | Politicians, life path 1 | 2,136 | 0.1081 | 0.1110 | −0.0028 | −0.0161 to +0.0105 | 0.6755 |
| C2 | Actors, life path 3 | 1,825 | 0.1041 | 0.1110 | −0.0069 | −0.0212 to +0.0074 | 0.8391 |
| C3 | Scientists, life path 7 | 1,207 | 0.1077 | 0.1109 | −0.0032 | −0.0206 to +0.0143 | 0.6523 |
| C4 | Executives, life path 8 | 687 | 0.1208 | 0.1112 | +0.0096 | −0.0139 to +0.0331 | 0.2246 |

**Experiment 23 (registration osf.io/2gjfq).** The award rule was tested on Wikidata: all people born 1800–2005 with a day-precise birth date and at least one award carrying a date, excluding people matched to OGDB by identifier and people sharing a birth date and a family name with any ADB or OGDB record. Events were distinct calendar years with an award. This left 255,896 people and 456,977 events. The registration fixed the interpretation in advance: the earlier result would count as replicated only if p < 0.01 and the difference reached +0.0033, the lower limit of the interval in experiment 21. The observed share was 0.1109 against 0.1111 expected (difference −0.0002, 95% interval −0.0011 to +0.0006, p = 0.6870). With reassignment restricted to 20-year birth cohorts the result was the same (p = 0.6886). The result of experiment 21 was therefore not replicated and is attributed to chance.

*Post-hoc check of the award data (not preregistered).* A self-published timing study found that a spurious award signal came from events shared by many people on one date and from the Olympic cycle (L0ad1ing, 2026). The award events of experiment 21 were therefore examined after both registered results were known (folder `2026-12-20_r3_award_diagnostics`). Even years held 50.5% of the events and years divisible by four 26.1%, close to the expected 50% and 25%. The 1,810 events on a date shared with another event fell in personal year 8 less often (11.82%) than the 3,271 events on unique dates (12.69%); restricted to unique dates the test gave 12.69% against 11.10% (p = 0.0034). With one event per person and year the result was 12.23% against 11.11% (p = 0.0087); with only the first award of each person, 12.21% against 11.09% (p = 0.0501). The excess was spread over occupations and came from OGDB people (OGDB p = 0.0053; ADB, 309 events, p = 0.31). No structural artefact of the kind found in the earlier study was detected; together with the failed replication, the result is best read as a false positive among thirty-three registered tests.

**Experiment 24 (registration osf.io/mnqpv).** The earlier rules for death, marriage, birth of a child and awards that can be computed from the birth date alone were tested on Wikidata people born 1800–2005 with a day-precise birth date, with the same exclusions of ADB and OGDB people as in experiment 23 and, in addition, people born on 1 January. Twelve rules from numerology, the Four Pillars, Nine Star Ki, Jyotish and Western astrology were applied to deaths, marriages, births of children and awards; natal positions were taken for 12:00 UT, and Sade Sati was tested only on people whose Moon sign is the same throughout the birth date in every time zone. The threshold was 0.05/12 = 0.00417, and the registration fixed in advance that a result passing it would count as support only if the observed share was at least 1.02 times the expected share. None of the twelve rules passed the threshold; the smallest p-value was 0.0531 (Table 9). Reassignment within 20-year birth cohorts gave the same conclusion for every rule. For the four death tests with 1.7 to 1.9 million events each, the intervals exclude excesses larger than about 0.07 percentage points. For the clash of branches at death the interval lay just below zero (−0.0008 to −0.0000), a difference in the direction opposite to the rule.

**Table 9. Experiment 24: preregistered tests of twelve date-only rules on Wikidata people (10,000 permutations, threshold 0.00417).**

| Code | Rule | Events | Observed | Expected | Difference | 95% interval | p |
|---|---|---|---|---|---|---|---|
| W1 | Death, personal year 9 | 1,854,883 | 0.1109 | 0.1111 | −0.0002 | −0.0006 to +0.0003 | 0.8003 |
| W2 | Marriage, personal year 2 or 6 | 175,593 | 0.2211 | 0.2222 | −0.0011 | −0.0031 to +0.0008 | 0.8683 |
| W3 | Birth of a child, personal year 3 or 6 | 467,503 | 0.2230 | 0.2222 | +0.0008 | −0.0003 to +0.0019 | 0.0822 |
| W4 | Marriage, year branch in six-harmony with day branch | 113,445 | 0.0842 | 0.0834 | +0.0009 | −0.0008 to +0.0025 | 0.1520 |
| W5 | Death, year branch clashes with day branch | 1,707,327 | 0.0829 | 0.0833 | −0.0004 | −0.0008 to −0.0000 | 0.9784 |
| W6 | Marriage, Nine Star Ki palace 4 or 7 | 113,445 | 0.2189 | 0.2176 | +0.0013 | −0.0003 to +0.0028 | 0.0531 |
| W7 | Death, Nine Star Ki palace 1 or 5 | 1,707,327 | 0.2226 | 0.2225 | +0.0001 | −0.0003 to +0.0005 | 0.2947 |
| W8 | Award, Nine Star Ki palace 9 | 98,322 | 0.1092 | 0.1091 | +0.0001 | −0.0011 to +0.0013 | 0.4392 |
| W9 | Death, Sade Sati | 151,539 | 0.2491 | 0.2500 | −0.0009 | −0.0031 to +0.0013 | 0.7921 |
| W10 | Death, Saturn in hard aspect to natal Sun | 1,707,327 | 0.1113 | 0.1111 | +0.0002 | −0.0003 to +0.0007 | 0.2222 |
| W11 | Marriage, Jupiter within 8° of natal Venus | 113,445 | 0.0443 | 0.0445 | −0.0002 | −0.0014 to +0.0010 | 0.6294 |
| W12 | Award, Jupiter within 8° of natal Sun | 98,322 | 0.0448 | 0.0446 | +0.0002 | −0.0011 to +0.0016 | 0.3779 |

Across the thirty-three registered tests, one passed its threshold and failed to replicate in a sample ninety times larger.

## 5. Deviations from protocol

1. Experiment 8: the first run stopped with an error before printing any result, because some ADB event dates imply ages above 110 years. A rule discarding such events was added and recorded before results were obtained.
2. Experiment 10 was declared exploratory in its protocol; it is listed in Table 1 for completeness.
3. Experiment 11: p-values for the three earlier samples were recomputed with a different seed and differ from the original reports in the third decimal place. The pooled estimate was not a pre-specified test.
4. Experiment 13: the analyses of athletes born before 1950 and of athletes linked to Gauquelin were added after the main result. The use of the Gauquelin series as a validation was decided after the result.
5. Experiment 15: people without a recorded male sex were assigned the women's rule; this was not stated in the protocol.
6. Experiment 17: the protocol stated 184 categories for the exploratory scan, a figure taken from the training part of experiment 12; applied to all people, the 300-member minimum gave 219. The timing tests used 52,635 of 52,928 people.
7. Experiment 21: the registered script stopped with a data-loading error before computing any statistic, because 6,853 of 24,539 OGDB records have an empty local date field. One line was changed so that the date part of the universal time is used for these records; the change was filed as an update to the registration and accepted before the analysis was run. For these records the birth date can differ from the civil date by one day.
8. Experiment 22: before registration the data-loading part was run on OGDB records and each rule function was called once on 50 events, the values being discarded; this is stated in the registration.
9. Experiment 21: the diagnostics of the award data (Section 4.12) were added after the registered results of experiments 21 and 23.
10. The planted-effect analysis, the stratified reassignment, the calibration of the numerology scan and the summary across tests (Section 4.11) were added during preparation of the manuscript.

## 6. Limitations

- **Simple rules only.** Planetary strength, yogas, natal aspects, counting from the Moon, the third level of Vedic periods, progressions, solar returns, house rulers, the outer planets, the strength of the day master, the useful element, hidden stems, the hour pillar, name numbers and combinations of conditions were not tested. Practitioners hold that judgement rests on such combinations; this study does not address that claim.
- **Source of the rules.** The rules were not verified against primary texts and no practitioner reviewed them.
- **Pre-specification without registration.** See Section 3.3. Only experiments 21 to 24 were preregistered, and on data the author already held.
- **Selected subjects.** Subjects are well-known people, mostly European and American, born in the 19th and 20th centuries. Career events are concentrated among politicians and military officers. The Four Pillars tradition developed in East Asia.
- **Editorial data.** ADB categories and events were assigned by its editors, and categories are broader than Gauquelin's criterion of eminence. Events from Wikipedia were extracted by a language model and checked only on a pilot sample.
- **Sensitivity of the natal samples.** The external positive control failed (Section 4.10), and the Gauquelin excess, although visible in ADB records of his subjects, may itself be an artefact of selection.
- **Reuse of data.** The same people and events were tested against many rules, and held-out parts were reused in later experiments.
- **Independence of the Gauquelin comparison.** The independent sample may still contain records gathered by collectors who followed Gauquelin's method.
- **Measurement error.** OGDB birth times are mostly rounded to the hour; the reliability of OGDB times was assumed from the description of the collection and not verified; the Wikidata matching error rate is unknown.
- **Events not covered.** Money-related events were not tested; each source had fewer than 200 day-dated events of this kind.

## 7. Conclusion

Thirty-three tests were preregistered on OSF before computation and run on people never analysed before. One passed its threshold, awards in numerological personal year 8, and it did not replicate in a sample ninety times larger. The last registered study applied twelve earlier rules that need only a birth date to up to 1.9 million Wikidata people; none of the twelve passed, and no difference exceeded 0.13 percentage points. These registered results agree with the eighteen earlier experiments on up to 60,101 timed births, in which none of 58 pre-specified tests passed and the results were distributed as expected by chance. The Gauquelin excess is present among his own subjects and absent among 7,591 independent athletes and five other independent groups. Of the rules that need an exact birth time, only Western transits to the midheaven and the descendant were tested under public registration, on about ten thousand OGDB people; planetary periods, divisional charts, houses and Gauquelin sectors were tested only without registration. Compound rules and the judgement of practitioners were not tested.

## Statements

**Use of AI tools.** The analysis code, the protocols and the text of this manuscript were produced with AI systems working at the author's direction through the Claude Code tool in December 2026: Claude Fable 5.2 (Anthropic, model identifier claude-fable-5-2) up to and including the protocol of the fourth registration (osf.io/mnqpv), and Claude Opus 5.5 (Anthropic, model identifier claude-opus-5-5) for the analysis of that registration and the subsequent revision of the manuscript. The extraction of events from Wikipedia was done by Claude Opus 5.5 through the Message Batches API. The author chose the questions and the systems to test, obtained the data and takes responsibility for the content. The list of rules for the Vedic experiments was additionally put, once, on 17 December 2026, to two other AI assistants through their web interfaces: Gemini (Google; the model selector of the saved conversation shows "Helium") and ChatGPT (OpenAI; the selector shows "6.2 Sol", reasoning level "High"). Their answers were used only to check the list against the tradition before the protocol was written; they produced no code, data or text of this manuscript. No human statistician reviewed the code.

**Author contributions (CRediT).** E. B.: conceptualization, data curation, funding acquisition, investigation, project administration, resources, supervision, validation, writing (review and editing). Software, formal analysis, visualization and the original draft were produced with the AI systems named above under the author's direction; the author is responsible for them.

**Ethics.** The study used published biographical data about public figures and involved no contact with any person. No ethics approval was sought. Only aggregate statistics are reported. Some ADB categories used in the exploratory scans concern health, addiction and crime; no individual is identified, and no prediction about any person was made or published.

**Funding.** The work was funded by the author. No external funding was received.

**Competing interests.** The author is the founder of Alesha AI, a company that develops an AI co-host for live streams; the company had no role in this study and has no interest in its results. The author has no financial or professional relationship with any provider of astrological services, with Astrodienst AG (beyond the purchase of the data licence at the standard price), or with the developers of the AI systems used (beyond ordinary paid subscriptions).

**Data and code availability.** Protocols, code, logs and result files for every experiment are kept in the project repository; a public archive with a persistent identifier will be provided before publication. Wikidata is released under CC0 and Wikipedia text under CC BY-SA 4.0; the OGDB files are distributed by their maintainer under open licences to the extent he can grant them (Section 2.1), and the OGDB export itself is not redistributed: readers download it from its site, identified by its SHA-256 checksum. The Astro-Databank export was used under a research licence from Astrodienst AG (licence item SADBY1), which requires the data to be kept confidential and forbids redistribution; individual records are therefore not published. The licence permits research use that reports anonymized statistics.

## Figures and supplementary material

- **Figure 1** (`fig1_forest`). Observed minus expected share for the 58 confirmatory tests, with 95% intervals from the permutation standard deviation (binomial approximation for experiments 1–8, 10 and 11).
- **Figure 2** (`fig2_gauquelin`). Share in key sectors, observed minus expected, in Gauquelin's series and in independent Astro-Databank groups.
- **Figure 3** (`fig3_scan_z`). Distribution of 22,080 z-scores of the natal scan against the standard normal density.
- **Supplementary table 2** (`supplement_registered_tests.csv`). The 33 preregistered tests of experiments 21 to 24 with sample size, observed and expected share, p-value, threshold and registration.
- **Supplementary table** (`supplement_tests.csv`). All 58 confirmatory tests with sample size, observed and expected share, standard deviation and its source, 95% interval, relative rate, p-value and threshold.

## References

- Benski, C., Caudron, D., Galifret, Y., Krivine, J.-P., Pecker, J.-C., Rouzé, M., and Schatzman, E. (1996). *The "Mars Effect": A French Test of Over 1,000 Sports Champions*. With a commentary by J. W. Nienhuys. Amherst, NY: Prometheus Books.
- Carlson, S. (1985). A double-blind test of astrology. *Nature*, 318(6045), 419–425. https://doi.org/10.1038/318419a0
- Dean, G., and Kelly, I. W. (2003). Is astrology relevant to consciousness and psi? *Journal of Consciousness Studies*, 10(6–7), 175–198.
- Dean, G., Mather, A., Nias, D., and Smit, R. (2022). *Understanding Astrology: A Critical Review of a Thousand Empirical Studies 1900–2020*. Amsterdam: AinO Publications.
- Ertel, S., and Irving, K. (1996). *The Tenacious Mars Effect*. London: Urania Trust.
- Gauquelin, M. (1955). *L'influence des astres: étude critique et expérimentale*. Paris: Éditions du Dauphin.
- Genovese, J. (2017). A test of numerology: Do birth numbers predict Nobel Prize winners? *Journal of Articles in Support of the Null Hypothesis*, 13(2), 49–56.
- Graff, T. (n.d.). Open Gauquelin Database. Data downloaded from https://opengauquelin.org and generated by https://github.com/tig12/g5. Timed-data CSV export dated 20 August 2023 (accessed December 2026).
- Hartmann, P., Reuter, M., and Nyborg, H. (2006). The relationship between date of birth and individual differences in personality and general intelligence: A large-scale study. *Personality and Individual Differences*, 40(7), 1349–1362. https://doi.org/10.1016/j.paid.2005.11.017
- Helgertz, J., and Scott, K. (2020). The validity of astrological predictions on marriage and divorce: a longitudinal analysis of Swedish register data. *Genus*, 76, 34. https://doi.org/10.1186/s41118-020-00103-5
- Kurtz, P., Nienhuys, J. W., and Sandhu, R. (1997). Is the "Mars effect" genuine? *Journal of Scientific Exploration*, 11(1), 19–39.
- L0ad1ing (2026). *astro-timing-study: Does astrology time life events better than chance?* Code, preregistrations and results, not peer reviewed. GitHub. https://github.com/L0ad1ing/astro-timing-study (accessed 20 December 2026).
- Musch, J., and Grondin, S. (2001). Unequal competition as an impediment to personal development: A review of the relative age effect in sport. *Developmental Review*, 21(2), 147–167. https://doi.org/10.1006/drev.2000.0516
- Narlikar, J. V., Kunte, S., Dabholkar, N., and Ghatpande, P. (2009). A statistical test of astrology. *Current Science*, 96(5), 641–643.
- Nienhuys, J. W. (1997). The Mars effect in retrospect. *Skeptical Inquirer*, 21(6), 24–29.
- Nosek, B. A., Ebersole, C. R., DeHaven, A. C., and Mellor, D. T. (2018). The preregistration revolution. *Proceedings of the National Academy of Sciences*, 115(11), 2600–2606. https://doi.org/10.1073/pnas.1708274114
- Phillips, D. P., Ruth, T. E., and Wagner, L. M. (1993). Psychology and survival. *The Lancet*, 342(8880), 1142–1145. https://doi.org/10.1016/0140-6736(93)92124-C
- Phipson, B., and Smyth, G. K. (2010). Permutation P-values should never be zero: calculating exact P-values when permutations are randomly drawn. *Statistical Applications in Genetics and Molecular Biology*, 9(1), Article 39. https://doi.org/10.2202/1544-6115.1585

*Reference details were checked against Crossref and online bibliographic records on 18–20 December 2026. The author list of Benski et al. follows the Open Gauquelin documentation of the CFEPP test; the page range of Nienhuys (1997) follows secondary citations. The preferred citation of the Open Gauquelin Database has been requested from its maintainer. The cited works were not read in full; statements about them rest on abstracts and secondary descriptions and must be checked against the originals before submission.*
