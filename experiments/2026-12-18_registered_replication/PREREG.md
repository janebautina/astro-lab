# Experiment 21. Registered repeat test of rules that need only the date of birth

*English translation of the Russian original, `PREREG.ru.md`. The Russian text is the record written at the time.*

Written on 18.12.2026, before the calculation. The full text for the public registry, in English: `REGISTRATION.md`.

## Why

The earlier protocols have no independent timestamp. This experiment is registered in a public registry before the calculation.

## Data

Only records on which these rules have never been computed: public people of Astro-Databank who were not included in the earlier experiments (ratings B, C, DD, X, XX and previously excluded AA/A), and people of the Open Gauquelin Database (OGDB) with dated events. Before registration only the number of people and events was counted.

## Tests

| Code | Event | Hit |
|---|---|---|
| R1 | Marriage | Personal year 2 or 6 |
| R2 | Death | Personal year 9 |
| R3 | Prize, award | Personal year 8 |
| R4 | Death | The branch of the year clashes with the branch of the birth day |
| R5 | Death | Transiting Saturn in conjunction, square or opposition to the natal Sun, orb 5° |

Control: the set of event ages is transferred to another person from the same source, 10,000 permutations, seed 20270101. Threshold p < 0.01 (five tests), one-sided p.

## Protection against running before registration

The script `run.py` does not run until the folder contains a file `REGISTERED` with the registration address. The checksum of the script is recorded in `REGISTRATION.md`. The code check (`--check`) runs only on the people of the earlier experiments.
