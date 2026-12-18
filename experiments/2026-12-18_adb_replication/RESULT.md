# Experiment 8. Rules on death and marriage on the people of Astro-Databank: result

*English translation of the Russian original, `RESULT.ru.md`. The Russian text is the record written at the time.*

The calculation was carried out on 18.12.2026 according to `PREREG.md` with one amendment, recorded before the results were obtained (events at an age of more than 110 years are not used). Code: `run.py`, shared module `../engine.py`.

## Conclusion

No rule was confirmed. The rule on marakas shows nothing on accurate data and a large sample. The rule on marriage (period of the lord of the 7th house) gave a small excess in the expected direction on both parts but did not pass the threshold.

## Training part (37,307 people with charts, 5,000 permutations)

| Variant | People | Events | Observed proportion | Under permutations | Difference | Std. deviation | p |
|---|---|---|---|---|---|---|---|
| D-AD | 16542 | 16542 | 0.3570 | 0.3590 | −0.0019 | 0.0036 | 0.7097 |
| D-MD | 16542 | 16542 | 0.3553 | 0.3629 | −0.0076 | 0.0034 | 0.9868 |
| D-BOTH | 16542 | 16542 | 0.1456 | 0.1498 | −0.0041 | 0.0026 | 0.9422 |
| M1-MD | 2609 | 3056 | 0.2009 | 0.1935 | +0.0075 | 0.0056 | 0.0980 |
| M1-AD | 2609 | 3056 | 0.1999 | 0.1940 | +0.0059 | 0.0071 | 0.2082 |
| M2 | 2609 | 3056 | 0.3105 | 0.3165 | −0.0060 | 0.0081 | 0.7754 |
| M3 | 2609 | 3056 | 0.2471 | 0.2484 | −0.0014 | 0.0078 | 0.5713 |

After the age amendment there are 16,542 deaths on the training part (previously 16,590). D-AD and M1-MD went to the holdout part.

## Holdout part (15,621 people with charts, one test, threshold p < 0.025)

| Variant | People | Events | Observed proportion | Under permutations | Difference | Std. deviation | p |
|---|---|---|---|---|---|---|---|
| D-AD | 7014 | 7014 | 0.3564 | 0.3551 | +0.0014 | 0.0055 | 0.4115 |
| M1-MD | 1120 | 1280 | 0.2125 | 0.1982 | +0.0143 | 0.0087 | 0.0586 |

No variant passed the threshold.

## How to read this

- **Death and marakas.** With a standard deviation of 0.0055, a difference of about 0.011 or more would have passed the threshold. The observed value is +0.0014. Together with experiment 1 these are two independent samples (about 32 thousand deaths in total) with no signs of an association. The explanation "the birth time was inaccurate" is weaker here: in this sample 0.36 of the records are rounded to the hour against 0.68 for Gauquelin.
- **Double transit and transit of Jupiter for marriage (M2, M3).** The differences are negative or zero, as in experiment 3.
- **Period of the lord of the 7th house (M1-MD).** The difference is positive on both parts (+0.0075 and +0.0143), p = 0.098 and 0.0586. The threshold of 0.025 was not passed, so this is not a finding. In experiment 3, on the Gauquelin database, the same variant gave −0.0015 on the training part. If there is an association, it is small: one to one and a half extra marriages per hundred.

## What was not tested

Strength of the grahas, yogas, counting from the Moon and from Venus, upapada lagna, navamsha, the third level of periods. The rules on children and career were not calculated on this sample.
