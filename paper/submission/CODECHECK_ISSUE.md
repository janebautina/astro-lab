# CODECHECK request (draft, NOT submitted)

To be opened by the author from her own GitHub account as an issue on https://github.com/codecheckers/register
with the template "New community CODECHECK", after the preprint is posted. The text below follows that template
(checked 19 Dec 2026).

## Conditions to meet first

- [ ] Preprint posted on PsyArXiv; DOI added to `codecheck.yml` and `README.md`.
- [ ] OGDB maintainer's reply received. Community CODECHECKs accept only public data. If the CSV licence stays unclear,
      say so in the request and let the editor decide; the codechecker then downloads the CSV from opengauquelin.org.
- [ ] Events extracted from Wikipedia (`msgbatch_01CreoGqKbT1Gja4KHyBVFgB.jsonl`) deposited in a public archive
      (Zenodo or the OSF project) under CC BY-SA 4.0, as text derived from Wikipedia. Without this file the check
      would need a paid run of a language model and would not give the same events.
- [ ] Derived files (`ogdb_wikidata.csv`, `events.csv`) deposited, or the codechecker regenerates them with the scripts.
- [ ] Certificate number: look at the newest issues in the register and take the next free `YYYY-NNN`.

## Issue title

Evgeniya Bautina | 2027-NNN

## Issue body

- [ ] The work is published: journal article, conference paper, or preprint on a discipline-specific/curated preprint server or in a Zenodo community with independent curation.
  Link: https://doi.org/[PsyArXiv DOI]
- [ ] Code and data are public. Link: https://github.com/janebautina/astro-lab ; inputs: [archive DOI]
- [x] I am an author of the work, or I have talked to the authors.

**Repository**: https://github.com/janebautina/astro-lab

**Workflow**: Preprint "No evidence that birth-moment rules predict life events: pre-specified permutation tests of
Vedic and Western astrology, Gauquelin sectors, the Chinese Four Pillars and numerology". The request covers one
result only: experiment 22 (Table 8), fifteen preregistered rules tested on Open Gauquelin Database people
(registration https://osf.io/8bwyt, analysis script identified there by its SHA-256 checksum). The other registered
experiments use a licensed Astro-Databank export that cannot be shared, so they are out of scope.

- Requirements: Python 3.11, `requirements.txt` (pyswisseph 2.10.3.2, numpy 2.4.6); no ephemeris files needed.
- Inputs: OGDB `ogdb-time.csv` (file dated 2023-08-20, from https://opengauquelin.org/downloads), Wikidata events
  (CC0), events extracted from Wikipedia [archive DOI]. SHA-256 checksums of all inputs are in `codecheck.yml`.
- How to run: `REPRODUCE.md`, steps 1-4, then `python experiments/2026-12-18_registered_grid_ogdb/run.py`.
  The script fixes its random seed; on the same inputs its output is identical to `run.log` in the same folder.
  Run time: about one minute (52 seconds on an Apple laptop, 19 Dec 2026; that rerun reproduced `run.log` exactly).
  Steps 1-4 (matching to Wikidata, charts, Wikidata events) take longer and depend on network access.
- What to compare: `experiments/2026-12-18_registered_grid_ogdb/run.log` against Table 8 of the preprint.
- Note on data: the OGDB site describes its data as open under a Creative Commons licence, but no page names the
  licence of the CSV export; the maintainer was asked on 19 Dec 2026 [update with his reply].
- AI use: all code was written by an AI system (Claude) at the author's direction; the paper states this.
