# Preregistration: awards in numerological personal year 8, third independent sample

Prepared 18 December 2026 for a public registry (OSF). Author: Evgeniya Bautina. Follow-up to registration osf.io/v4q32.

## 1. Background

Registration osf.io/v4q32 tested five rules. One passed its threshold: prizes and awards fell in personal year 8 in 0.1238 of cases against 0.1111 expected (p = 0.0045, 5,081 events). An earlier, unregistered test of the same rule on other people had given the opposite direction (0.0895 against 0.1115, p = 0.9930, 1,498 events); the pooled difference was +0.0053 (z = +1.24). This study tests the rule once more on a third sample.

## 2. Data already collected

Yes. On 18 December 2026 the author downloaded from Wikidata (CC0) all award statements (property P166) that carry a date qualifier (P585), for humans with a day-precise Gregorian birth date between 1800 and 2005. Before registration only numbers of people and events were counted (script option `--count`). The share of awards in personal year 8 was not computed on these people in any form. The code was run in full only on the Astro-Databank people already analysed, where it gave 0.0892 against 0.1110 (earlier figure 0.0895; the small change is due to counting distinct years instead of distinct dates). The author cannot prove this to a third party.

## 3. Hypothesis

A1 (one-sided): awards fall in personal year 8 more often than expected under reassignment of birth dates.

Personal year = 1 + (birth day + birth month + calendar year of the award − 1) mod 9. The author expects that the rule will not be confirmed.

## 4. Sample and exclusions

- People: Wikidata humans with exactly one day-precise Gregorian birth date, born 1800–2005.
- Events: distinct calendar years in which the person received at least one award (date precision year or finer), 1700–2026, with 0 < award year − birth year < 110. Several awards in one year count once.
- Excluded, to keep the sample independent of the two earlier ones: (a) people matched to the Open Gauquelin Database by Wikidata identifier; (b) people who share a birth date with any Astro-Databank or OGDB record and whose English label contains a word (three letters or more, accents removed) of that record's family name; (c) people who share a birth date with such a record and have no English label. Rule (b) removes some unrelated people; this is accepted.

Counted before registration: 255,896 people and 456,977 events. Of 293,464 people downloaded, 6,000 were excluded for more than one birth date, 3,151 as matched to OGDB by identifier, 24,283 by rule (b) or (c), and 4,134 for no award year in range (see `count.log`).

## 5. Analysis

Statistic: share of events in personal year 8. Null: each person's set of event ages (award year minus birth year) is reassigned to another person's birth date; 10,000 permutations, seed 20270103. p = (1 + b)/(1 + 10,000). The rule is confirmed if p < 0.01. Observed share, permutation mean and standard deviation, and a 95% interval are reported whatever the outcome.

Secondary, descriptive: the same test with reassignment restricted to people born in the same 20-year interval.

Interpretation fixed in advance. The sample is large, so a very small difference can pass the threshold. The difference will be compared with the estimate of registration osf.io/v4q32 (+0.0127, 95% interval +0.0033 to +0.0222):

- p < 0.01 and difference of +0.0033 or more: the earlier result is replicated.
- p < 0.01 and difference below +0.0033: a difference is detected but it is smaller than the earlier estimate; reported as such and not as a replication.
- p ≥ 0.01: not replicated; the result of osf.io/v4q32 is then attributed to chance.

Script `run.py`, SHA-256 `ca81e213f7045905d651067862d782564cf6c70cdee98e262fcee80d329857b6`; it refuses to run until a file with the registry address exists.

## 6. Limits stated in advance

- Award dates in Wikidata are mostly given to the year; only the year is used.
- Wikidata awards are uneven: honours, orders, sports medals and prizes are mixed, and coverage depends on country and period.
- Exclusion of Astro-Databank people relies on birth date and family name, because Astro-Databank records carry no Wikidata identifier; a person whose name is spelled very differently could remain.
- People of the earlier samples who lack an exact match are not the only link: the earlier OGDB events also came from Wikidata, but for different people.
- Code and protocol were written with an AI system (Claude, Anthropic) at the author's direction.
