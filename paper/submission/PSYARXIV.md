# PsyArXiv submission (draft, NOT submitted)

To be submitted by the author from her own OSF account after the statistician's report and the corrections.
Field names follow the OSF Preprints form; check them against the live form when submitting.

## Before submitting

- [ ] Corrections from the statistician's report made; numbers rechecked against the logs.
- [ ] Header date in `paper/paper.md` changed from "Manuscript draft, 18 December 2026" to the submission date.
- [ ] Acknowledgement of the statistician added, if he agrees to be named.
- [ ] `python paper/build.py` run; whole PDF checked page by page.
- [ ] Commit pushed to GitHub; the commit hash noted below.
- [x] Reply from the OGDB maintainer read (20 Dec 2026); licence sentences in the paper and README updated.

## Form fields

**Title:** No evidence that birth-moment rules predict life events: pre-specified permutation tests of Vedic and
Western astrology, Gauquelin sectors, the Chinese Four Pillars and numerology

**Author:** Evgeniya Bautina (ORCID 0009-0004-3897-2259)

**Primary file:** `paper/build/paper.pdf`

**Supplementary files** (OSF project linked to the preprint):
- `paper/supplement_tests.csv`: the 58 confirmatory tests of experiments 1-20.
- `paper/supplement_registered_tests.csv`: the 33 preregistered tests of experiments 21-24.
- Link to the code repository: https://github.com/janebautina/astro-lab (commit: ______).

**Licence:** CC BY 4.0 (text and figures). The code keeps its MIT licence in the repository.

**Subjects** (pick the closest from the PsyArXiv list on the form): Meta-science; Quantitative Methods;
Social and Behavioral Sciences.

**Tags:** astrology; Gauquelin; Mars effect; Jyotish; BaZi; numerology; permutation test; replication; null result;
preregistration

**Abstract:** the structured abstract of `paper/paper.md` (Background, Methods, Results, Conclusions; about 300 words).
Copy it from the final version of the paper, not from this file, so that the numbers match. If the form limits the
length, use `paper/submission/ABSTRACT_200.md`.

## Author assertions

**Conflict of interest:** No. "The author has no financial or professional relationship with any provider of
astrological services, with Astrodienst AG (beyond the purchase of the data licence at the standard price), or with
the developers of the AI systems used (beyond ordinary paid subscriptions)."

**Public data:** Available in part.
- Links: https://github.com/janebautina/astro-lab (code, logs, aggregate results); https://opengauquelin.org (OGDB,
  downloaded by the reader); https://www.wikidata.org (CC0).
- Explanation for the part not shared: "The Astro-Databank export is licensed from Astrodienst AG under terms that
  require the records to be kept confidential and forbid redistribution. Readers can buy the same licence; the steps
  are in REPRODUCE.md. Only aggregate statistics are reported."

**Public preregistration:** Available, for experiments 21-24 only.
- Links: https://osf.io/v4q32, https://osf.io/8bwyt, https://osf.io/2gjfq, https://osf.io/mnqpv
- Type: analysis plan and study design.
- Note for the form if there is a free-text field: "Experiments 1-20 had written protocols that were not publicly
  registered; the paper says so in Section 3.3."

## After posting

- Add the preprint DOI to `codecheck.yml` (`paper: reference`) and to `README.md`.
- Then open the CODECHECK request (`paper/submission/CODECHECK_ISSUE.md`).
