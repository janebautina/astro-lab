# Experiment 12. Search for links between the birth chart and what a person became

*English translation of the Russian original, `PREREG.ru.md`. The Russian text is the record written at the time.*

Written on 18.12.2026, before the calculation. Up to this point only the number of people and groups had been counted and the fast chart calculation had been cross-checked.

## Question

Is there in our data a link between the position of the grahas in the houses and a person's membership of a group (occupation, traits, family, circumstances of death)? The rules of the tradition are not used here: any link is sought.

## Data

Astro-Databank, export of 14.12.2026: public figures with a rating of AA or A, a time, coordinates, latitude up to 60°, a Gregorian date. 60,101 people in total; 30% (17,722) are held out by a hash of the key.

Groups: the categories of the source at the second and third level (for example, "Vocation : Sports" and "Vocation : Sports : Basketball") that contain at least 300 people in the training part. There are 184 such groups.

## Features

120 chart features: the sign of the lagna (ascendant) (12) and the house of each of the nine grahas from the lagna (9 × 12). The signs of the grahas by themselves are not tested: they depend on the year and the season of birth, and they cannot be separated from demography.

In total 184 × 120 = 22,080 tests.

## Control

Within each group a person's date of birth is replaced by the date of another person of the same group born in the same 20-year interval; the time of day and the place remain the person's own. This preserves the distribution of time of day, seasons and years of birth in the group; only the joint position of the sky and the hour of birth is destroyed.

When the date is shifted, the chart is computed by a fast method (daily Swiss Ephemeris table, lagna by formula). Cross-check against the exact calculation on 3,000 people: the sign of the lagna matched for 3,000, the signs of the grahas in 23,996 cases out of 24,000.

## Procedure

1. Training part, 500 permutations, seed 20261218. For each test z = (observed count − mean under permutations) / standard deviation.
2. Overall picture: how many tests gave |z| > 3 and |z| > 4 against the number expected with no link at all (59.6 and 1.4 out of 22,080 for a normal distribution).
3. The twenty tests with the largest |z| go to the holdout part: 5,000 permutations, one test each, p one-sided in the same direction. Bonferroni-corrected threshold: p < 0.0025.
4. Only a link that passes the threshold on the holdout part is considered a regularity.

## What to expect

- The groups overlap and are nested, and the features within a family are dependent, so the tests are not independent.
- Gauquelin's well-known claim (Mars for athletes after rising and culmination) falls into this scan as a special case: Mars in the 12th and 9th houses for the group "Vocation : Sports". Some of the people in the export are taken from Gauquelin's own data.
- The categories were assigned by the editors of the source and reflect their selection of people.
- A negative result is recorded in the same way as a positive one.
