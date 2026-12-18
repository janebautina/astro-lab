# Experiment 11. Marriage in the mahadasha of the 7th house lord: test on new people and pooled estimate

*English translation of the Russian original, `PREREG.ru.md`. The Russian text is the record written at the time.*

Written on 18.12.2026, before the calculation. Up to this point only the number of people and marriages had been counted on the new sample.

## Where the hypothesis comes from

Variant M1-MD (the mahadasha lord on the day of the marriage rules the 7th house or is placed in it) gave: on the Gauquelin database −0.0015 (experiment 3, training part); on Astro-Databank +0.0075 (p = 0.098) and +0.0143 (p = 0.0586) (experiment 8). The threshold was not passed anywhere.

## New sample

People in the Gauquelin database with a chart and a marriage with an exact date, whose marriages have not yet entered the M1-MD calculation: everyone except the 887 people of the training part of experiment 3. This includes the holdout part of the Gauquelin database, records with a recovered time and people for whom the marriage date is available only in Astro-Databank.

- Marriage dates: Wikidata, Wikipedia and Astro-Databank together; dates of one person closer than 60 days are counted as one marriage.
- Chart: by the Astro-Databank time, if the person is there with a rating of AA or A; otherwise by the time in the Gauquelin database.
- Age at marriage up to 110 years.

The result is 728 people and 899 marriages. The people of experiment 8 are not included here (only those who are not in the Gauquelin database were taken there).

Caveat: 407 of these people were in the holdout part of experiment 3, where the neighbouring variant M1-AD was tested (antardasha; +0.0146, p = 0.2096). Variant M1-MD was not computed on them.

## Tests

1. **New sample, one test.** The proportion of marriages with a hit against permutations (transfer of a person's marriage ages to someone else's chart), 10,000 permutations, seed 20261218, p one-sided, threshold p < 0.05.
2. **Pooled estimate over four independent samples** (Gauquelin database: training part; Astro-Databank: training and holdout parts; new sample). The differences are combined with weights inverse to the square of the standard deviation under permutations; the pooled difference, its standard error and the interval ±1.96 errors are given. For this, variant M1-MD on the training part of the Gauquelin database is recomputed with the same seed in order to obtain the standard deviation.

## How to read

- The rule is considered confirmed only if the new sample passes the threshold.
- The power of the new sample is low: with 899 marriages the standard deviation is expected to be about 0.010, that is, a difference of size 0.010 will pass the threshold in roughly one case out of four. Therefore the main number will be the interval of the pooled estimate: it shows what largest size of the link is still compatible with the data.
- The pooled estimate is slightly inflated: on the training part of Astro-Databank, variant M1-MD was chosen as the best of four.
