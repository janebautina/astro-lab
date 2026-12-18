# Experiment 6. Repeat test of a candidate: appointments during the transit of Jupiter through the lagna sign

*English translation of the Russian original, `PREREG.ru.md`. The Russian text is the record written at the time.*

Written on 17.12.2026, before the calculation. Up to this point only the number of people and events had been counted on the new sample.

## Where the hypothesis comes from

In experiment 5 the feature "appointment with transiting Jupiter in the lagna (ascendant) sign" gave z = +3.55 on the training part and p = 0.044 on the holdout part (the threshold of 0.01 was not passed). Here it is tested on people who did not take part in experiments 1–5.

## Hypothesis

The proportion of appointments falling on days when transiting Jupiter is in the sign of the natal lagna is higher than with shuffled charts.

## Data

An independent sample, 1,206 people unambiguously matched to Wikidata:

- Group A: Open Gauquelin Database records with known Universal Time but without a Gauquelin or Müller series number.
- Group B: French records without Universal Time in the file. The time was reconstructed from the civil time of birth (`scripts/french_time.py`); the coordinates were taken as the centre of the department. Births in 1940–1945 and births in departments 57, 67, 68 in 1871–1918 are excluded.

Check of the time conversion method on 10,946 French records with known Universal Time: the discrepancy is no more than 5 minutes for 97.9% of records before 1891, for 99.6% for 1891–1911, for 100% for 1911–1915 and for 99.9% from 1916 onwards.

Events: appointments, the same definition as in experiments 2–5. The sample contains 403 people and 1,709 appointments. There is no overlap with the people of experiments 1–5.

## Test

One hypothesis, one test. The control is the same: transfer of a person's set of event ages to another person's chart, 5,000 permutations, seed 20261217. The p-value is one-sided. Threshold: p < 0.05.

## Power

There are six times fewer events than in the training part of experiment 5. There the standard deviation of the proportion under permutations was about 0.0030 with 2,012 people; here, with 403 people, it is expected to be about 0.0067. If the true difference equals 0.008–0.010 (as in experiment 5), the probability of passing the threshold is approximately 30–45%.

Consequence: p < 0.05 will support the hypothesis; p ≥ 0.05 will not refute it but will leave it unanswered.

## Limitations

- In group B the coordinates are approximate (centre of the department); a longitude error of up to one degree shifts the lagna by no more than one degree.
- Group B consists mainly of French politicians born in 1880–1920.
