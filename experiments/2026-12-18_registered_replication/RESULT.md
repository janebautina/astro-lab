# Experiment 21. Result of the registered replication

*English translation of the Russian original, `RESULT.ru.md`. The Russian text is the record written at the time.*

Registration: osf.io/v4q32 (DOI 10.17605/OSF.IO/V4Q32), update 1 accepted on 18.12.2026.
Script `run.py`, SHA-256 9f3b2ca7…8529, run once after the update was accepted. Log: `run.log`.
The deviation from the original record is described in `DEVIATIONS.md`.

People with events: 15,331 (Astro-Databank 5,058, Open Gauquelin Database 10,273). Permutations: 10,000. Threshold p < 0.01.

| Rule | Events | Proportion | Expected | Difference | 95% interval | p | Outcome |
|---|---|---|---|---|---|---|---|
| R1 marriage, personal year 2 or 6 | 2,680 | 0.2082 | 0.2218 | −0.0136 | −0.0297 … +0.0025 | 0.9531 | not confirmed |
| R2 death, personal year 9 | 13,676 | 0.1132 | 0.1111 | +0.0021 | −0.0032 … +0.0074 | 0.2205 | not confirmed |
| R3 award, personal year 8 | 5,081 | 0.1238 | 0.1111 | +0.0127 | +0.0033 … +0.0222 | 0.0045 | **confirmed by the registered criterion** |
| R4 death, clash of branches | 13,676 | 0.0852 | 0.0834 | +0.0018 | −0.0029 … +0.0065 | 0.2342 | not confirmed |
| R5 death, Saturn to the Sun | 13,676 | 0.1099 | 0.1111 | −0.0012 | −0.0066 … +0.0041 | 0.6720 | not confirmed |

## Secondary calculation from section 9 of the registration: pooling with the earlier sample

Inverse-variance weighting. It does not change the verdict.

| Rule | Earlier difference | New difference | Pooled | z |
|---|---|---|---|---|
| R1 | +0.0097 | −0.0136 | +0.0007 | +0.14 |
| R2 | +0.0018 | +0.0021 | +0.0019 | +1.15 |
| R3 | −0.0220 | +0.0127 | +0.0053 | +1.24 |
| R4 | −0.0032 | +0.0018 | −0.0013 | −0.85 |

## How to read R3

By the criterion written down in advance, R3 passed the threshold. This must be reported as it is.
At the same time, the earlier sample gave a deviation in the opposite direction for the same rule (p = 0.9930),
and the pooled estimate does not differ from zero (z = +1.24). The two samples contradict each other.
The rule cannot be considered established until it is repeated on a third, independent sample.

## Secondary calculation from section 9: proportions by source (descriptive)

Log: `by_source.log`. Expected proportions were not computed separately by source.

| Rule | Astro-Databank: events, proportion | Open Gauquelin Database: events, proportion |
|---|---|---|
| R1 | 1,061; 0.2102 | 1,619; 0.2069 |
| R2 | 4,523; 0.1196 | 9,153; 0.1100 |
| R3 | 309; 0.1197 | 4,772; 0.1241 |
| R4 | 4,523; 0.0898 | 9,153; 0.0829 |
| R5 | 4,523; 0.1088 | 9,153; 0.1105 |
