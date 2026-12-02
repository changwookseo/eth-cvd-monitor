# Verified evidence input

This directory is read by the MACRO runner before slots are sealed. Commit only
evidence whose source, original status and timestamps have been verified.
Each item is a JSON envelope and a same-stem .payload file. Existing
automation/intake.py validates the digest and chronology, imports forecasts
before outcomes, and links outcome packets by the exact ledger forecast ID
and target definition. No packages have qualified yet.

Forecast metadata retains origin_at (the model reference, daily reset when
applicable), input_cutoff_at, generated_at (actual calculation), and published_at (with
independent publication evidence). Preserve the original publication bytes.
Outcome payloads require the matching original target/horizon and a verified
label availability time. Store.capture records actual first observation
time and never treats a late import as available for an earlier slot.
