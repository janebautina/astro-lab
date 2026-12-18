# Deviations from registration osf.io/v4q32

## 1. Script stopped before any result (18 December 2026)

The registered script (SHA-256 87d0a7e0…8b6b) stopped with an error while loading data, before any
test statistic was computed: 6,853 of 24,539 Open Gauquelin Database records have an empty local
`DATE` field and carry only `DATE-UT`. No outcome was seen.

Change, decided before any result: where the local date is empty, the date part of `DATE-UT` is used
as the birth date. One line of `run.py` was changed; nothing else. For these records the date can
differ from the civil date by one day when the birth was within the time-zone offset of midnight.

New SHA-256 of `run.py`: 9f3b2ca7ba0650e7e64272dc23c1ddc322ff25ed96175f36b0ace1b30e318529.
After the change only the data-loading part was executed to confirm that it completes
(15,331 people with events: 5,058 Astro-Databank, 10,273 OGDB). No outcome was computed.

Update 1 was submitted on OSF on 18 December 2026 (justification and a note appended to the summary;
the attached file remains the original). The analysis will be run only after the update is accepted.
