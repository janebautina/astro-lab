# Request for an independent statistical and computational review

*Text for the project posting and the first message to the reviewer. To be sent by the author.*

## Project title

Independent review of a null-result manuscript: permutation tests of astrological timing rules and a replication of the Gauquelin "Mars effect"

## Short description (for the posting)

I am an independent researcher preparing a manuscript for a peer-reviewed journal. The manuscript reports that none of 58 pre-specified tests of astrological rules (Vedic, Western, Gauquelin sectors, Chinese Four Pillars, numerology) performed better than chance on about 78,000 timed births of public figures. The conclusion is negative: the rules do not work.

The analysis code and the first draft were produced with an AI system (Claude, Anthropic) at my direction. No human statistician has reviewed the work. Before submission I need a qualified person to check the statistical method and the astronomical calculations, and to tell me plainly what is wrong.

I am looking for someone with experience in permutation tests and multiple comparisons, and ideally in positional astronomy (ephemerides, rise and culmination times, diurnal arcs).

Estimated effort: 5 to 10 hours. Deliverable: a written report.

## What I ask you to check

1. **The null model for timing rules.** Each person's set of event ages is reassigned to another person's birth chart, and the event date is recomputed as the new birth date plus the original age. Is this a valid null for the question "do events fall in the indicated periods more often than chance", given that ages at events and period lengths are both non-uniform? What does it fail to control for?
2. **The null model for natal features.** Birth dates are exchanged within an occupational group and a 20-year birth interval, keeping clock time and place. Is this valid for the Gauquelin sector claim?
3. **Astronomical calculations.** Gauquelin sectors from the diurnal arc (36 sectors, sector 1 at rise, sector 10 at upper culmination), tropical and sidereal longitudes, transits. Swiss Ephemeris (pyswisseph 2.10.3.2, Moshier mode).
4. **Multiple testing.** Thresholds are Bonferroni-corrected within each experiment and not across the paper. Is the way this is reported acceptable?
5. **Sensitivity.** A planted-effect analysis and minimum detectable effects are reported. Do they support the statement that effects above about one percentage point are unlikely?
6. **Conclusions.** Does any sentence in the abstract or conclusion claim more than the analysis supports?
7. **Code.** Read the core engine and at least two experiments, and run what can be run (see below). Report any error that could change a result.

## What you will receive

- The manuscript (`paper/paper.md`, about 6,600 words), three figures and a table of all 58 tests.
- The full code repository (98 files, Python 3.11): for every experiment a protocol, a script, a log and a result file.
- An internal audit report listing the weaknesses already known to me.

## Important limitation on data

Part of the data is a licensed export of Astro-Databank (Astrodienst AG). The licence forbids redistribution, so I cannot send it. This affects what can be re-run:

| Can be re-run by you | Cannot be re-run without your own licence |
|---|---|
| Experiments on the Open Gauquelin Database (open licence) with events from Wikidata: Vedic period rules, the exploratory timing scan, the Gauquelin series A1–A6 | Experiments on Astro-Databank records: the independent Gauquelin samples, Sade Sati, Four Pillars, numerology, Western transits |

For the Astro-Databank experiments you can review the code and the logs, and I can run any additional check you specify and send you the output.

## Known weaknesses (so that you do not spend time rediscovering them)

- The protocols were written before computation but were not deposited in a public registry; in the version history each protocol was committed together with its result. One follow-up replication of five rules has now been registered on OSF before computation.
- The rules were taken from modern textbooks with the help of AI assistants and were not verified against primary texts.
- An external positive control (relative age effect in sport) was not confirmed.
- The same people and events were tested against many rules; held-out parts were reused.
- Events from Wikipedia were extracted by a language model and checked only on a pilot sample.

## What I would like in the report

- A list of errors, ordered by how much they could change the conclusions.
- For each of the seven points above: acceptable, acceptable with changes, or not acceptable, with reasons.
- Any additional analysis you consider necessary before submission.
- Whether you would be willing to be named in the acknowledgements. This is entirely your choice.

## Practical

- Confidentiality: the manuscript is unpublished; please do not share it.
- I will give access to the code through a private repository or an archive, whichever you prefer.
- Language: English.
