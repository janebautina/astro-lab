# Experiment 7. Check of birth time accuracy

*English translation of the Russian original, `PREREG.ru.md`. The Russian text is the record written at the time.*

Written on 17.12.2026, before the calculation. This is not a test of a rule but a check of data quality.

## Question

Could rules that depend on the lagna (ascendant) have worked on our data if the birth time is recorded inaccurately?

## Data

10,736 people from experiments 1–5 (training and holdout parts together). The birth time is taken from the Open Gauquelin Database file: the DATE column (civil time), and if it is empty, DATE-UT.

## What is calculated

**A. How the minutes are recorded.** The proportion of records with a time exactly on the hour (:00), on the half hour (:30), on the quarter hour (:15, :45), a multiple of 5 minutes, and with other minutes. If the time is recorded accurately, about 1/60 of the records (0.017) should fall on :00. The same by century of birth.

**B. Sensitivity of the chart to a time shift.** The birth time of each person is shifted by −60, −30, −15, −5, +5, +15, +30, +60 minutes. For each shift, the proportion of people is calculated for whom the following changed: the lagna sign, the D10 lagna, the D7 lagna, the Moon sign; and the proportion of appointments for which the mahadasha lord or the antardasha lord changed.

**C. Expected proportion of erroneous charts from rounding alone.** Assumption: a record "exactly on the hour" means a true time within ±30 minutes, "on the half hour" and "on the quarter hour" within ±15 minutes, other minutes within ±2.5 minutes; the error is uniform. For each person 20 random shifts are taken (seed 20261217), and the proportion of cases with a changed feature is calculated. This is a lower bound: systematic delay in recording and witness errors are not included in it.

**D. Comparison of the feature families of experiment 5** (from the already saved `train_all.json`; there are no new tests). Four families that do not depend on the lagna (Jupiter and Saturn from the Moon and from the Sun; 288 tests) are compared with seven that depend on the lagna (504 tests): the number of features with |z| > 2 and the largest |z|. With no association at all, a proportion of 0.0455 is expected.

## How to read

- If rounding makes a small proportion of lagnas erroneous, the negative results of experiments 1–6 for rules with the lagna sign remain valid.
- If the D10 and D7 lagna changes for most people, variants C3 and B3 of experiments 2–4 could not be tested on these data, and this will be recorded.
- Part D is descriptive: no conclusion about significance is drawn from it.
