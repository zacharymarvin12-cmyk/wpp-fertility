# Cold-README test 1 (non-builder)

Tester did not build the package. Allowed reading: `/workspace/lab/products/wpp-tfr-error-table/README.md` only. No `RESULTS.md`, `PREREG`, `REVIEW*`, `tests/`, `src/`, or `outputs/` under that product folder was opened. No files in that folder were edited except this new report. No one was contacted; work stayed local; nothing was spent.

## Times (America/New_York, EST)

- Start: Wednesday, Nov 18, 2026, 8:42:07 AM EST (America/New_York). Recorded with `date` as `Wed Nov 18 13:42:07 UTC 2026`.
- End: Wednesday, Nov 18, 2026, 8:42:35 AM EST (America/New_York). Recorded with `date` as `Wed Nov 18 13:42:35 UTC 2026`, after the lookups, bulk/CSV commands, and the weak_guide search on the dumped table.
- Elapsed: 28 seconds (0.5 minutes).

## Install

The test brief required a fresh venv at `/tmp/coldtest-tfr`. The README install block does not mention a virtualenv; it only shows `pip install -e /workspace/lab/products/wpp-tfr-error-table`. The venv was created as required, then that install command was run:

```bash
python3 -m venv /tmp/coldtest-tfr
source /tmp/coldtest-tfr/bin/activate
pip install -e /workspace/lab/products/wpp-tfr-error-table
```

Install succeeded (`lab-tfr-lookup-0.1.0`).

## Commands

Two countries of the tester's choice (not the Korea examples in the README):

```bash
tfr-lookup USA
tfr-lookup NGA
```

Both exited 0. USA came back as "United States of America (USA / UN 840)", F1 realized-TFR tercile **low**. Nigeria came back as "Nigeria (NGA / UN 566)", F1 realized-TFR tercile **high**. Neither lookup printed a `weak_guide` flag.

Documented bulk/CSV usage (dump written under `/tmp` so nothing landed in the product folder):

```bash
tfr-lookup --csv-path
tfr-lookup --dump-csv /tmp/tfr_errors.csv
tfr-lookup --csv /tmp/tfr_errors.csv USA
```

All three exited 0. `--csv-path` printed `/workspace/lab/products/wpp-tfr-error-table/src/tfr_lookup/data/lookup.csv` (that file was not opened). `--dump-csv` wrote `/tmp/tfr_errors.csv` and reported "795 lines". Looking up USA from that dump matched the default `tfr-lookup USA` output.

## weak_guide

Task: find one country flagged `weak_guide` if any exist. The dumped table (not product `src/`) has a `weak_guide` column. All 794 data rows are `no`; flagged count is 0. No country is flagged. That matches the README line "No tercile triggered the flag."

## Output: n=1 wording and TopDown / confound disclosures

**n=1 wording: yes**, on both country lookups and on the `--csv` replay. Exact printed line:

`Each row is one realized error (n=1) at this country and horizon, not this country's accuracy. Not a claim that WPP is inaccurate.`

**TopDown disclosure: yes.** Exact printed line:

`Internal only. A public pooled-MAPE page already exists (TopDown Econ, https://topdownecon.com/wpp-accuracy).`

**Shared-realized confound disclosure: yes.** Exact printed line:

`Both errors that use WPP 2024 estimates as realized TFR subtract the same later revision (shared-realized confound). A descriptive re-score of the screen pair against each vintage's own later 5-year estimates (labels, not annual means) gave ρ = 0.215, 95% CI [0.055, 0.361], n = 194; it does not change the held-out call.`

## Stumbles

**None.** All three tasks completed from the README alone, with no errors and no need to open forbidden files. The README already states that no tercile is flagged `weak_guide`; the dump confirmed it.

## 15-minute line

**PASS.** Finished in 0.5 minutes, inside the 15-minute line.
