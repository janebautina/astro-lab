# Sensitivity analysis (added after the main experiments)

*English translation of the Russian original, `README.ru.md`. The Russian text is the record written at the time.*

Written on 18.12.2026 while preparing the paper. This is not a test of a hypothesis but a test of the method itself: if an association of known size is artificially introduced into the data, will the permutation test find it.

## Method

The real events and the Sade Sati rule (experiment 14) are taken. For a randomly chosen proportion of the events that did not fall on Sade Sati, the date is shifted by the nearest number of days (in steps of 30, no more than 2,000 in either direction) at which the event falls on Sade Sati. In this way the proportion of hits rises by a specified amount. Then the same permutation test as in experiment 14 is carried out (2,000 permutations, seed 20261218).

Introduced increase: death 0.005, 0.010, 0.020; marriage 0.010, 0.020, 0.030.

Result: `run.log`.

## Additional robustness checks (`robustness.py`)

Added after the reviewer's comments, without thresholds. Result: `robustness.log`.

1. Mars in the key sectors for the Astro-Databank athletes who were excluded from the independent sample (collected by Gauquelin or found in his database). Question: is the Gauquelin effect visible in the data and categories of Astro-Databank itself.
2. Calibration of the free search over numerology: the spread of z and the number of combinations with |z| > 2 on 20 artificial sets in which the day and month of birth are shuffled among all people of the same decade.
3. Tests SS1, SS2 (Sade Sati), Z1 (Four Pillars (BaZi), spouse star in the year) and W2 (Saturn to the Sun and Moon) with permutation only within the stratum "sex × 20-year birth interval", 5,000 permutations.
