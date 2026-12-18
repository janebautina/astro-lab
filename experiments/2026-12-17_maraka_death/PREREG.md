# Experiment 1. Death in maraka periods

*English translation of the Russian original, `PREREG.ru.md`. The Russian text is the record written at the time.*

Written on 17.12.2026, before the calculation. Up to this point only the number of eligible people had been counted; not a single coincidence of death dates with periods had been computed.

## Question

Does the date of death fall in a Vimshottari period ruled by a maraka more often than with shuffled charts?

## Rule of the tradition

Marakas of a chart: the lords of the signs of the 2nd and 7th houses from the lagna (ascendant) and the grahas placed in the 2nd or 7th house.

- Houses are counted by signs from the lagna.
- The sign lords are the classical ones: Mars (Aries, Scorpio), Venus (Taurus, Libra), Mercury (Gemini, Virgo), Moon (Cancer), Sun (Leo), Jupiter (Sagittarius, Pisces), Saturn (Capricorn, Aquarius).
- Rahu and Ketu do not rule signs; they are marakas only if they are placed in the 2nd or 7th house.

## Three variants of the hit criterion

| Variant | Hit |
|---|---|
| V1 | The antardasha lord on the day of death is a maraka |
| V2 | The mahadasha lord on the day of death is a maraka |
| V3 | Both lords (of the mahadasha and of the antardasha) are marakas |

## Data

A person is included in the experiment if all of the following hold:

1. An Open Gauquelin Database record with a Gauquelin series number (GQID) or a Müller series number (MUID).
2. The Universal Time of birth is known; coordinates are present and not flagged as doubtful.
3. The record is unambiguously matched to Wikidata.
4. There is a single date of death with day precision: all dates from Wikidata and from Wikipedia (event type "death", year not taken from context) agree. In case of a discrepancy the person is excluded.

Number of people, counted before this file was written: 6,360 in the training part, 2,793 in the holdout part.

Caveat on the reliability of the time. According to the published description of the method of Gauquelin and Müller, the birth time was taken from civil registry records, which corresponds to a rating of AA. We have not verified this: in the database itself only 75 records are linked to a scan of the certificate.

## Calculation

- Swiss Ephemeris (built-in Moshier model), Lahiri ayanamsha, true nodes.
- Vimshottari from the position of the Moon, year of 365.25 days, two levels: mahadasha and antardasha.
- Chart calculation code: `astro/chart.py`; charts: `scripts/compute_charts.py`.

## Control

Permutation test, 10,000 permutations, generator seed 20261217.

In each permutation the age at death (in days from birth) is randomly permuted among people: the chart of person A is assigned the age at death of person B, and the hit is evaluated on the date "birth of A plus age of B". In this way both the set of charts and the distribution of ages at death are preserved; only the link between a chart and its own date of death is destroyed.

Statistic: the proportion of hits. The p-value is one-sided (the rule predicts more hits): p = (1 + number of permutations with a proportion not less than the observed one) / (1 + 10,000).

## Testing procedure

1. On the training part all three variants are calculated. Threshold with the Bonferroni correction for three tests: p < 0.0167.
2. The variant with the smallest p on the training part is tested on the holdout part. Threshold: p < 0.05.
3. The rule is considered confirmed only if the selected variant passed the threshold on the holdout part. The test on the holdout part is done once.

The split into parts is defined by a hash of the record key (30% in the holdout part) and does not depend on this experiment.

## What is recorded in the outcome

For each variant and part: the number of people, the observed proportion of hits, the mean proportion under permutations, the difference, p. A negative result is recorded in the same way as a positive one, in `RESULT.md` next to this file.

## What this experiment does not test

- Other ways of defining marakas (lords of the 8th and 12th houses, counting from the Moon, strength of the grahas).
- Transits and finer periods.
- The ability to predict the year of death: only the association of the date with the period is tested.

No conclusions are drawn about living people: the experiment includes only the deceased.
