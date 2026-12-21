# Reproducing the results

This file says which results an outside reader can reproduce, with what data, and how.
Astro-Databank (ADB) data are licensed from Astrodienst AG, must be kept confidential and cannot be redistributed,
so any result that depends on ADB records can be checked only by someone who buys the same licence.

## Environment

- Python 3.11, packages in `requirements.txt` (pyswisseph 2.10.3.2, numpy 2.4.6).
- Swiss Ephemeris is used with the built-in Moshier ephemeris (`FLG_MOSEPH`); no ephemeris files are needed.
- Every script fixes its random seed, so a rerun on the same data gives the same numbers. In experiment 24 the
  permutations run in 8 processes; each block of 100 has its own seed, so the result does not depend on the number of processes.

## What can be reproduced from open data

| Result | Registration | Data needed | Reproducible without ADB? |
|---|---|---|---|
| Experiment 22: 15 rules on OGDB people | osf.io/8bwyt | OGDB; OGDB-Wikidata matches; events from Wikidata and Wikipedia | Yes in principle; the Wikipedia events were extracted by a language model and are reproduced only approximately (see below) |
| Experiment 23: awards in personal year 8 | osf.io/2gjfq | Wikidata awards; OGDB; ADB for the exclusions | No: the exclusion of ADB people needs the ADB export |
| Experiment 24: twelve date-only rules | osf.io/mnqpv | Wikidata deaths, marriages, children, awards; OGDB; ADB for the exclusions | No, for the same reason |
| Experiments 1-4, 11, 13 (OGDB parts) | not registered | OGDB; Wikidata and Wikipedia events | As for experiment 22 |
| Experiments using ADB | experiment 21 (osf.io/v4q32) and most unregistered ones | ADB export | Only with an ADB licence |

Without the ADB exclusions experiments 23 and 24 can still be rerun on all Wikidata people; the result is then a test on
a slightly larger sample that overlaps with ADB, not the registered test.

## Steps

1. Open Gauquelin Database: download `ogdb-time.csv` from https://opengauquelin.org (read its terms first) into `data/raw/ogdb/`.
2. Match OGDB records to Wikidata: `python scripts/match_ogdb_wikidata.py` (writes `data/interim/ogdb_wikidata.csv`).
3. Charts: `python scripts/compute_charts.py` (writes `data/interim/charts.jsonl`).
4. Events from Wikidata: `python scripts/fetch_events.py`.
5. Events from Wikipedia: `python scripts/extract_events.py` sends article texts to Claude Opus 5.5 through the Message Batches API.
   This step costs money and its output can differ slightly from run to run. The extraction prompt is in the script;
   the extracted events can be deposited with the public archive so that this step can be skipped.
6. Wikidata samples for experiments 23 and 24:
   `python scripts/fetch_wikidata_awards.py`, `python scripts/fetch_wikidata_award_labels.py`,
   `python scripts/fetch_wikidata_events.py death`, `... marriage`, `... child`.
   Wikidata changes every day, so counts made later will differ from those in the registrations.
7. Run an experiment: `python experiments/<folder>/run.py`. Registered scripts refuse to run without the file `REGISTERED`
   in their folder; their SHA-256 checksums are given in the registrations and must match before a run.

## Steps for a reader with their own Astro-Databank licence

ADB records cannot be passed on, so a checker of the ADB-based results must buy a licence from Astrodienst AG in
their own name and download the XML export themselves. Then:

1. Do steps 1-3 and 6 above (OGDB, its Wikidata matches, OGDB charts, Wikidata samples). For the Wikipedia events
   (step 5) the author can give the extracted events file directly, so that the paid extraction need not be repeated.
2. Put the export at `data/raw/adb/unz/adb_export_261214_0930.xml` (the path is fixed in `experiments/engine.py` and the
   scripts; a symbolic link to the checker's own file with that name is enough). The code is not changed for this, so
   the SHA-256 checksums of the registered scripts stay valid.
3. Match ADB and OGDB people: `python scripts/match_adb_ogdb.py data/raw/adb/unz/adb_export_261214_0930.xml`
   (writes `data/interim/adb_ogdb.csv`; on the author's export this gives a file identical to the one used).
4. Descriptive counts: `python scripts/describe_data.py`, compared with `paper/data_description.log`.
5. Run each experiment: `python experiments/<folder>/run.py`, compared with its `run.log`.

The study used the export of 14 December 2026. A later export contains new and corrected records and lacks deleted
ones, so counts and results may differ slightly; differences in the third decimal place of shares are expected.
The scripts that load data into the project's Supabase database (`load_*.py`, `compute_charts_adb.py`) are not needed.

## Experiment numbers and folders

The numbers are those used in the paper; each folder's protocol gives its number in its first line.

| Experiment | Folder in `experiments/` |
|---|---|
| 1 | `2026-12-17_maraka_death` |
| 2-4 | `2026-12-17_timing_rules` |
| 5 | `2026-12-17_pattern_scan` |
| 6 | `2026-12-17_jupiter_lagna_replication` |
| 7 | `2026-12-17_birth_time_check` |
| 8 | `2026-12-18_adb_replication` |
| 9 | `2026-12-18_precise_time_vargas` |
| 10 | `2026-12-18_venus_marriage` |
| 11 | `2026-12-18_marriage_mahadasha_final` |
| 12 | `2026-12-18_natal_scan` |
| 13 | `2026-12-18_gauquelin_sectors` |
| 14 | `2026-12-18_sade_sati` |
| 15 | `2026-12-18_bazi_annual` |
| 16 | `2026-12-18_bazi_luck_pillars` |
| 17 | `2026-12-18_numerology` |
| 18 | `2026-12-18_nine_palaces` |
| 19 | `2026-12-18_western` |
| 20 (positive control) | `2026-12-18_birth_month_control` |
| 21 (osf.io/v4q32) | `2026-12-18_registered_replication` |
| 22 (osf.io/8bwyt) | `2026-12-18_registered_grid_ogdb` |
| 23 (osf.io/2gjfq) | `2026-12-18_registered_award_year8` |
| 24 (osf.io/mnqpv) | `2026-12-18_registered_wikidata_dates` |
| Sensitivity and robustness (Section 4.11) | `2026-12-18_sensitivity` |
| Post-hoc check of the award data of experiment 21 (Section 4.12) | `2026-12-20_r3_award_diagnostics` |

## Files kept for checking

Each experiment folder holds the protocol (`PREREG.md` or `REGISTRATION.md`), the script, the full output (`run.log`)
and a summary (`RESULT.md`). The logs are the primary record; numbers in the paper are copied from them.

Descriptive counts of the data (Sections 2 and 3.1 of the paper) are recomputed by `scripts/describe_data.py` into
`paper/data_description.log`; it reads only local files and prints aggregate counts only. The paper is built into
PDF and DOCX by `python paper/build.py` (needs pandoc and Google Chrome).

## CODECHECK (draft, not submitted)

A community CODECHECK (https://codecheck.org.uk) is free and done by volunteers. It requires a preprint on a curated
server, a public repository with the code, a README with run instructions, `codecheck.yml` and a LICENSE file, and
public input data. Licensed data are not accepted for a community check.

Only experiment 22 (osf.io/8bwyt) qualifies: it uses OGDB, Wikidata and Wikipedia only. Experiments 21, 23 and 24 need the
Astro-Databank export (as data or for exclusions) and cannot be checked this way. `codecheck.yml` in the repository root lists
the output and the input checksums.

Open questions before a request can be made:
1. Open Gauquelin Database: the maintainer replied on 20 Dec 2026 to the letter in `paper/submission/OGDB_LETTER.md`.
   To the extent he is entitled to decide, GPL, FDL and CC BY-SA 4.0 apply to all files downloadable from the site; some
   historical sources have no clear licence; files generated by his code may be published if the origin is cited
   ("Data downloaded from https://opengauquelin.org and generated by https://github.com/tig12/g5"). Because the rights in
   some sources are unclear, the plan is not to re-host the CSV itself: the codechecker downloads it from the site and
   checks its SHA-256 checksum. The derived files (charts, Wikidata matches) can be deposited with that citation.
   If the site later serves a newer file, the counts may differ.
2. Licence for the code: MIT (`LICENSE`), chosen 19 Dec 2026.
3. The preprint and the public repository must exist first.
4. The request is a GitHub issue on https://github.com/codecheckers/register, opened from the author's account.
