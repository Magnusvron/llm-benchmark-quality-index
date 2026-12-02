# Provenance of the three rating sheets

This note documents how the files in `02_scoring/raw_scores/` were produced and two
irregularities found during a later audit (December 2026). **The original Excel files
are kept unchanged**; corrections are recorded here instead.

## Collection

| Sheet | Rater | Date entered in sheet | File last modified |
|---|---|---|---|
| `BQAI_scoring_GomezOlvera.xlsx` | R. Gómez Olvera | 2026-05-13 | 2026-05-13 |
| `BQAI_scoring_Miranda.xlsx` | C. E. Miranda Rocha | **2026-12-05** (see below) | 2026-05-13 |
| `BQAI_scoring_Terven.xlsx` | J. Terven | 2026-05-12 | 2026-05-12 |

All three sheets were generated from the same template on 2026-05-10 and completed on
12–13 May 2026. C. E. Miranda Rocha collated the three files before they were committed
(commit `d3483cd`, 2026-05-14); this is why the `lastModifiedBy` metadata of the
Gómez Olvera sheet shows his name.

## Irregularities

1. **Date field of the Miranda sheet.** The cell records 5 December 2026, a date after the
   commit. It is a day/month entry error made during collation (12/05/2026 read as
   month/day); the sheet was completed in May 2026, as the file metadata and commit date show.
   The cell is left as is.
2. **Shared free-text notes.** The Gómez Olvera and Miranda sheets contain identical optional
   notes for nine benchmarks (GSM8K, FrontierMath, CLadder, MMLU, HellaSwag, HumanEval, BBQ,
   HHH and BIG-bench). Notes do not enter any computation.
   The numerical scores of these two sheets are no more similar to each other than to the
   third sheet: identical dimension scores are 29/210 (Gómez Olvera–Miranda),
   30/210 (Gómez Olvera–Terven) and 24/210 (Miranda–Terven); mean absolute differences are
   0.063, 0.056 and 0.114.

## Consequences for reported results

None of the numbers change. BQAI scores are the unweighted mean of the three sheets
(no consensus round); ICC and κ are computed on the raw sheets. Readers who wish to treat
the Gómez Olvera and Miranda sheets as non-independent can drop either one: dropping the
Gómez Olvera sheet changes no tier assignment, and dropping the Miranda sheet changes two
(GAIA, HLE). Dropping the Terven sheet changes two (GPQA Diamond, MMLU-Pro).

## Reproducing the checks

```bash
python 02_scoring/provenance_check.py
```
