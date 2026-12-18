# Experiment 20. Positive control: birth month of athletes

*English translation of the Russian original, `PREREG.ru.md`. The Russian text is the record written at the time.*

Written on 18.12.2026, before the calculation. Up to this point only the number of people by sport and by year of birth had been counted.

## Why

All previous experiments gave a negative result. It must be shown that the database and the method of comparison are able to detect a real link between the date of birth and a person's fate when one exists. Such a link is known from the literature: the relative age effect. Children in sport are divided into groups by year of birth; those born right after the cutoff date are older and bigger than their peers and pass selection more often.

## Claim

In European football and in hockey the cutoff date in most countries is 1 January. Therefore among professional players there should be more people born in January–March.

## Tests

| Code | Group (Astro-Databank category), born from 1960 onward | Hit |
|---|---|---|
| C1 | Vocation : Sports : Soccer (Eur.Football), 778 people | Birth in January, February or March |
| C2 | Vocation : Sports : Hockey, 175 people | The same |

Comparison: people in the database outside the category "Vocation : Sports", born in the same decades. Control: the "player" labels are randomly assigned to people within each decade (players and the comparison group together), 10,000 permutations, seed 20261218. Bonferroni-corrected threshold p < 0.025, p one-sided.

## Descriptive

- Footballers born before 1960 (youth academies were less developed then).
- Baseball players born from 1960 onward: in the USA the cutoff fell on 1 August, an excess of August–October is expected.
- All athletes born from 1960 onward.
- Proportions by quarter for footballers.

## Limitations

- The cutoff date differed between countries and changed over time (in England it was 1 September for a long time). This weakens the effect but does not create a false one.
- A negative result is recorded in the same way as a positive one: it would mean that the database is poorly suited to finding weak links.
