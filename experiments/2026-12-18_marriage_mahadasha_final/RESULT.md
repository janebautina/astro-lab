# Experiment 11. Marriage in the mahadasha of the 7th house lord: result

*English translation of the Russian original, `RESULT.ru.md`. The Russian text is the record written at the time.*

The calculation was carried out on 18.12.2026 according to `PREREG.md` without deviations. Code: `sample.py`, `run.py`. 10,000 permutations.

## Conclusion

On new people the rule was not confirmed (p = 0.2049). Pooled estimate over four samples: +0.0076, interval from −0.0001 to +0.0154. The link is either absent or very small: no more than one and a half extra marriages per hundred.

## Numbers

| Sample | People | Marriages | Observed proportion | Under permutations | Difference | Std. deviation | p |
|---|---|---|---|---|---|---|---|
| New (the test of this experiment) | 728 | 899 | 0.2136 | 0.2042 | +0.0094 | 0.0108 | 0.2049 |
| Gauquelin, training | 887 | 1118 | 0.1905 | 0.1920 | −0.0015 | 0.0096 | 0.5788 |
| Astro-Databank, training | 2609 | 3056 | 0.2009 | 0.1934 | +0.0075 | 0.0056 | 0.0969 |
| Astro-Databank, holdout | 1120 | 1280 | 0.2125 | 0.1982 | +0.0143 | 0.0087 | 0.0583 |

Pooled difference +0.0076; standard error 0.0039; interval from −0.0001 to +0.0154; z = +1.93.

The p values for the three earlier samples were recomputed with a different seed and differ from experiments 3 and 8 in the third decimal place.

## How to read this

- The confirmatory test was not passed; the rule remains unconfirmed.
- Three samples out of four give a difference of the same sign, and the pooled estimate sits right on the boundary: z = 1.93 against the usual boundary of 1.96. At the same time it is slightly inflated, because on the training part of Astro-Databank this variant was chosen as the best of four.
- Even if the link is real, its size is known: a period that takes up about 20% of life contains not 20% but about 20.8% of marriages, at most 21.5%. For predicting the date of marriage for a particular person this is useless.
- To reliably distinguish a link of size 0.0076 from zero, the standard error must be about 0.0027 (a ratio of 2.8), and at present it is 0.0039. This requires roughly twice as many marriages as there are in all our data (6,353), that is, about 13 thousand.
