# Code walkthrough: follow one access-control finding

## Start in `access_audit/cli.py`

`main()` reads command-line options, converts the assessment date, calls `run_access_tests()`, optionally calls the AI-drafting module, and then asks the reporting module to write the files. This is the entry point.

## Follow the data into `access_audit/engine.py`

- `REQUIRED_COLUMNS` documents the minimum data contract for each CSV.
- `_read_csv()` checks the file and mandatory columns before reading rows.
- `load_inputs()` reads the four source exports.
- `_unique_index()` builds a dictionary keyed by a unique identifier. This is important because identity joins become ambiguous when keys are duplicated.
- `_truthy()` normalizes common values such as `true`, `yes` and `enabled`.
- `_is_terminated()` interprets the HR status and effective termination date.
- `run_access_tests()` executes the six checks and creates `Finding` objects.
- `summarize()` counts findings by severity and records which tests produced exceptions.

## Trace AC-01 manually

1. Open `data/sample/hr_users.csv` and find `U1002`. The sample records that this user is terminated.
2. Open `data/sample/directory_accounts.csv` and find `U1002`. The directory export records the account as enabled.
3. In `run_access_tests()`, find the section labelled `Test 1`. It joins the HR and directory dictionaries by lower-cased `user_id`.
4. `_is_terminated()` returns true for the HR record. `_truthy()` returns true for the directory account state.
5. The code creates a `Finding` with ID `AC-LEAVER-U1002`, severity `CRITICAL`, an evidence sentence and a suggested remediation.
6. `reporting.py` writes that object to JSON, CSV, Markdown and HTML.

The same trace method works for any other test: locate the test section, identify the fields it reads, follow the condition and inspect the `Finding` it creates.

## Follow the optional AI code

`ai_assist.py` is separate. `draft_finding_language()` first checks for an API key, creates an API client, submits the synthetic findings and parses the returned JSON. It accepts only IDs that already exist in the deterministic findings list. That means a model cannot introduce a new finding ID through this function. The rule engine remains the authority for detection and severity.

## Make a safe modification exercise

Change the overdue-review severity rule from more than 30 days to more than 45 days. Update the relevant test so it proves that a review 40 days overdue is Medium and a review 50 days overdue is High. Run the full test suite before committing. This is a practical way to demonstrate that you understand the code rather than only the README.
