SWYNEX DATA ANALYST INTERNSHIP — TASK 01
Project: Clean transaction records

FILES
- retail-sales-raw.csv: original supplied input; leave unchanged.
- retail-sales-clean.csv: accepted cleaned records.
- retail-sales-quarantine.csv: deduplicated rows excluded due to invalid dates and/or missing unit_price; includes quarantine_reason.
- quality-log.csv: processing counts and decisions.
- validation-results.csv: three validation cases with expected result, observed result and evidence.
- clean_transactions.py: reproducible cleaning script.

TOOLS
Python 3, pandas, and NumPy.

PROCESS
1. Read the supplied CSV (525 rows, 8 fields).
2. Remove exact duplicate rows, keeping the first occurrence. Do not remove distinct rows only because amounts match.
3. Parse date strictly using YYYY-MM-DD. Rows with invalid dates are quarantined.
4. Quarantine rows with missing unit_price. If a row has both issues, it is counted once in the quarantine total.
5. For accepted rows, trim category labels and convert them to title case.
6. Add sales_amount: quantity multiplied by unit_price for non-returned rows; returned rows receive 0.00.
7. Save accepted rows and quarantined rows separately and record quality metrics.

RESULTS
- Input rows: 525
- Exact duplicate rows removed: 25
- Rows after exact deduplication: 500
- Invalid dates after deduplication: 10
- Missing unit_price after deduplication: 8
- Rows with both issues: 1
- Total quarantined: 17
- Accepted clean rows: 483
- Remaining duplicate order IDs in clean output: 0

ASSUMPTIONS
- Exact duplicate means every field in a row matches; keep the first copy.
- order_id is a text identifier and is not converted to a number.
- Dates must match the ISO format YYYY-MM-DD exactly.
- Missing unit_price is not imputed because no authoritative replacement value is supplied.
- Category cleanup is limited to trimming surrounding spaces and title-casing.
- returned=1 indicates a returned transaction; sales_amount is set to zero for this exercise's non-returned sales calculation.

LIMITATIONS
- No external price lookup or imputation was performed.
- The supplied data dictionary describes fictional practice data; results are limited to this dataset.
- The task brief does not define additional business rules for negative values or unusual quantities, so no unsupported corrections were made.
- Validation T02 and T03 use explicit test inputs; T03 uses synthetic examples labeled in the validation evidence.

REPRODUCIBILITY
Run:
    python clean_transactions.py retail-sales-raw.csv

The script writes retail-sales-clean.csv, retail-sales-quarantine.csv and quality-log.csv in the current folder.
