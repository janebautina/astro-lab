# Preregistration: replication of five birth-date rules on records not previously analysed

Prepared 18 December 2026 for submission to a public registry (OSF or AsPredicted). Author: Evgeniya Bautina.

## 1. Have any data been collected for this study already?

Yes, and this must be stated precisely. The data exist and are in the author's possession: the Open Gauquelin Database (OGDB) with life events from Wikidata and Wikipedia, and a licensed export of Astro-Databank (ADB) dated 14 December 2026.

The rules below were tested earlier on 52,928 ADB public figures with birth times rated AA or A. Those people are excluded here. This study uses only records on which these rules have never been computed:

- ADB public figures not used earlier (ratings B, C, DD, X, XX, and AA/A records excluded earlier), not matched to OGDB;
- OGDB people with dated events.

Before registration, only the numbers of people and events in these records were counted. No test statistic, hit share or p-value was computed on them. The analysis code was run only on the previously analysed people, to check that it reproduces the earlier results. The author cannot prove this to a third party; the registration fixes the hypotheses, the code and the thresholds from this date on.

## 2. Hypotheses

Each hypothesis is the claim of the tradition, tested one-sided.

- **R1 (numerology).** Marriages fall in personal years 2 or 6 more often than expected. Earlier result: 0.2323 against 0.2222 (p = 0.059, n = 4,322).
- **R2 (numerology).** Deaths fall in personal year 9 more often than expected. Earlier: 0.1129 against 0.1110 (p = 0.18).
- **R3 (numerology).** Prizes and awards fall in personal year 8 more often than expected. Earlier: 0.0897 against 0.1111 (p = 0.997).
- **R4 (Chinese Four Pillars).** Deaths fall more often than expected in years whose branch clashes with the branch of the birth day. Earlier: 0.0810 against 0.0833 (p = 0.90).
- **R5 (Western astrology).** Deaths fall more often than expected when transiting Saturn is in conjunction, square or opposition (orb 5°) to the natal Sun. This is a date-only version of an earlier rule that also used the Moon (earlier: 0.2122 against 0.2096, p = 0.16).

The author's expectation is that none will be confirmed.

## 3. Dependent variable

For each rule, the share of events for which the rule's condition holds on the event date.

- Personal year: digit sum of birth day, birth month and the calendar year of the event, reduced to 1–9.
- Day branch: (Julian day number of the civil birth date + 49) mod 60, then mod 12. Year branch: (year − 4) mod 12, the year starting at Lichun (solar longitude 315°).
- Saturn and Sun: tropical longitudes at 12:00 UT of the event date and of the birth date, Swiss Ephemeris (Moshier).

## 4. Conditions

Observational study, no assignment. The comparison is the permutation distribution described in section 5.

## 5. Analyses

For each rule, each person's set of event ages (in days) is reassigned to another person of the same source (ADB or OGDB), and the event date is recomputed as the new person's birth date plus the original age. 10,000 random permutations, seed 20270101. The p-value is (1 + b)/(1 + 10,000), where b is the number of permutations with a share at least as large as observed.

A rule is confirmed if p < 0.01 (Bonferroni correction of 0.05 for five tests). The observed share, the mean and standard deviation under permutation, and a 95% interval for the difference will be reported for every rule whatever the outcome. A two-sided reading (standardized difference) will also be reported.

The analysis is the script `run.py`, SHA-256 `87d0a7e0356807d9a95622889b02a2a54f94c5e43a85c47830b495f31e7c8b6b`. It refuses to run until a file with the registry address exists.

## 6. Outliers and exclusions

Fixed in the code: Gregorian birth date from 1700; events with a full date between 1700 and 2026; event after birth and at an age below 110 years; for death, people with exactly one recorded death date. No other exclusions.

## 7. Sample size

Determined by the available records. Counted before registration: about 2,680 marriages (1,064 ADB, 1,619 OGDB), about 13,700 deaths (4,538 ADB, 9,153 OGDB) and about 5,100 prizes and awards (311 ADB, 4,785 OGDB). Final numbers after exclusions will be reported.

With these numbers the approximate detectable difference (one-sided 0.01, power 0.80, about 3.2 standard deviations) is 0.9 percentage points for the death rules, 2.5 for marriage and 1.4 for prizes. The study is therefore well powered for R2, R4 and R5 and weakly powered for R1: the earlier difference for R1 was 1.0 point.

## 8. Other

- All five results will be made public, including null results.
- ADB records of ratings B, C and DD have less reliable birth times and X records have none; the rules chosen need only the birth date.
- OGDB events were extracted partly by a language model; ADB events were entered by its editors. "Prize" in ADB and "award" in OGDB are pooled.
- The analysis code and this protocol were written with an AI system (Claude, Anthropic) at the author's direction.
- ADB data are used under a licence that forbids redistribution; only aggregate statistics will be published.

## 9. Interpretation and secondary analyses

The traditions state no effect size, so no smallest effect of interest is assumed. For each rule the upper limit of the 95% interval for the difference (observed share minus permutation mean) will be reported as the largest effect compatible with the data; a rule that is not confirmed will be described as not confirmed, with this limit, and not as proven absent. For R1 to R4, which repeat earlier tests exactly, an inverse-variance pooled difference of the earlier sample and this sample will be reported as a secondary, descriptive result; it will not change the confirmatory verdict. Results will also be shown separately for the two sources (ADB, OGDB) as descriptive. Any analysis not described here will be labelled exploratory. The script run.py is attached to the registration.

## 10. Title

Replication of numerological, Four Pillars and Saturn-transit rules for marriage, death and awards on previously unanalysed biographical records.
