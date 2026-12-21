# Response to reviewers: template and prepared answers

Шаблон ответа рецензентам. Готовые ответы на вопросы, которые рецензенты скорее всего зададут. Перед отправкой
каждый ответ сверить с текущей версией статьи: номера разделов, таблиц и числа могут измениться после правок по
отчёту статистика. Ответ пишется вежливо, по пунктам, на каждый пункт: что сказал рецензент, ответ, что изменено.

---

## Form of the letter

Dear Dr [editor],

Thank you for the reviews of manuscript [ID], "[title]". I am grateful to the reviewers for their careful reading.
Below I answer each comment in turn. Reviewer comments are in italics; changes in the manuscript are marked in
[colour / the tracked-changes version] and their location is given after each answer.

**Reviewer [N], comment [k].** *[quote the comment]*

Response: [answer].

Change: [what was changed, where: section, table, line]. / No change, because [reason].

---

## Prepared answers to likely comments

### A. Most experiments were not preregistered

Response: This is correct and the manuscript states it (Sections 3.3 and 5). The eighteen earlier experiments had
written protocols fixed before any outcome was computed, but these were not deposited in a public registry; they are
in the repository with their commit history. For this reason the four later studies (thirty-three tests) were
registered on OSF before computation and run on people never analysed before (Section 4.12). The conclusions rest
on these registered studies; the earlier experiments are reported in full so that no result is selected.

Change: [none / sentence added to the abstract making the distinction explicit].

### B. What is new compared with earlier tests

Response: The introduction (Section 1, paragraph "The study adds four things") lists the contributions: events
from sources independent of the birth-data collection, a between-person control that keeps each event's age,
Gauquelin's claims tested on people he did not collect with the excess traced to his own subjects, and several
traditions tested with one method. The closest earlier work, a self-published within-person study on Astro-Databank
(L0ad1ing, 2026), is cited; its null result agrees with ours under a different design.

### C. Accuracy of events extracted by a language model

Response: [Fill in after the extraction check is finished: a stratified random sample of 100 events used in the
analyses was checked against the source paragraph; N were wrong in the date, M in the type, K in the person;
checked by an independent AI pass and by a human reader, verdicts saved in the repository.] Errors of this kind
attenuate a true effect but cannot create one under the permutation null, because the null uses the same events.
The Wikidata-only registered studies (experiments 23 and 24), which do not use extracted events, reach the same
conclusion.

### D. Restricted data (Astro-Databank)

Response: The licence forbids redistribution, so individual records are not published (Data availability). Any
researcher can buy the same export from Astrodienst; REPRODUCE.md gives the steps, and an independent statistician
reproduced the analyses with his own licence [if true after the review]. The registered studies 22–24 use only open
data (OGDB, Wikidata, Wikipedia) and are fully reproducible from the public archive [DOI].

### E. Multiple testing and choice of thresholds

Response: Thresholds were Bonferroni-corrected within each experiment and fixed in the protocols (Section 3.5).
Across the paper, the sum of the thresholds of the 58 confirmatory tests is 0.65, the number of passes expected if
every null were true; none passed. Among the thirty-three registered tests one passed and failed to replicate.
The distribution of all standardized differences is close to N(0, 1) (Section 4.11).

### F. Could the method detect an effect at all (power, sensitivity)?

Response: Section 3.6 and 4.11 report planted effects (an increase of 1.05 percentage points in deaths during Sade
Sati gave z = 2.97) and detectable effect sizes per event type. We also report honestly that the external positive
control (relative age effect) failed in ADB athletes (Section 4.10), which limits the sensitivity of the natal
tests; the timing tests do not depend on it.

### G. Validity of the permutation null (exchangeability)

Response: For timing rules each person's complete set of event ages is moved to another chart, which keeps the
distribution of ages and the dependence among a person's events (Section 3.4). It does not keep the joint
distribution of cohort and age; tests repeated with reassignment within strata of sex and 20-year birth interval
gave the same results (Section 4.11), and experiment 23 was also run with cohort-restricted reassignment.
[Add the statistician's assessment.]

### H. Birth-time accuracy

Response: The main ADB analyses used only Rodden AA and A records; experiment 21, which tests date-only rules,
deliberately used other ratings. For 6,208 people present in both ADB and OGDB with a
local time in both, the two sources agree to the minute in 5,923 (Section 2.1). Experiment 9 used only births whose
minute is not a multiple of five. Errors in birth time attenuate effects that depend on the ascendant; the
date-only rules of experiments 21, 23 and 24 do not depend on birth time.

### I. Selection of rules: were the tested rules the ones astrologers actually use?

Response: The rules were taken from standard teaching of each tradition and fixed before testing; the protocols
give the source of each rule. We do not claim that no rule works, only that these widely taught rules did not.
The code makes it straightforward to test other rules, and we invite proposals for a registered test.

### J. The one registered test that passed (awards in personal year 8)

Response: It passed in experiment 21 (p = 0.0045, threshold 0.01) and was not replicated in a registered test on
456,977 award years (p = 0.69), with the criterion for replication fixed in advance. A post-hoc check found no
structural artefact (shared ceremony dates, Olympic or two-year cycles) of the kind reported in an earlier study
(Section 4.12, marked as not preregistered).

### K. Use of AI

Response: The statement on AI use names the systems and their roles. The author directed the work, checked the
results against the logs and takes full responsibility; the AI is not an author. All numbers in the manuscript are
copied from logs produced by the code in the repository, and the code was [independently reviewed by a
statistician / checked by CODECHECK, certificate ...].

### L. Precision of the ephemeris

Response: According to its documentation, the built-in Moshier ephemeris of the Swiss Ephemeris is accurate to about
one arc-second for the planets and a few arc-seconds for the Moon in the period covered [check the current
documentation before sending], far below the resolution of any rule tested (signs, houses, orbs of 5–8 degrees).
[If asked, rerun one experiment with the JPL-based ephemeris files and report that the results are identical.]

### M. Famous people are not representative

Response: Agreed; the samples are people with biographies in databases and encyclopaedias, and the manuscript says
so (Section 6). Astrological rules are claimed to hold for everyone, so a failure among famous people is still a
failure of the rule as stated; the result does not extend to claims about counselling or self-reflection.
