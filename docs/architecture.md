# Architecture and data flow

## Design objective

The engine separates data validation, control testing, AI assistance and reporting. Detection is deterministic and explainable. The AI component is optional and has no authority to change a finding's ID, severity, mapping or workflow state.

## Processing stages

1. **Ingestion:** read four CSV exports: HR users, directory accounts, privileged accounts and access reviews.
2. **Validation:** confirm required columns, unique HR/directory user IDs, required identifiers and date formats. Reject malformed input rather than silently continuing.
3. **Normalisation:** interpret common boolean values and compare identifiers case-insensitively.
4. **Rule execution:** execute AC-01 through AC-06. Each rule creates an evidence statement, severity, proposed remediation and indicative framework reference.
5. **Evidence generation:** write JSON and CSV for downstream processing, plus Markdown and HTML for analyst review.
6. **Optional language assistance:** pass only the synthetic findings to the configured AI model and accept drafts only for known finding IDs.
7. **Human review:** every finding remains `PENDING_ANALYST_REVIEW`.

## Input contracts

### `hr_users.csv`

`user_id`, `employment_status`, `termination_date` are mandatory. `termination_date` uses ISO format `YYYY-MM-DD`.

### `directory_accounts.csv`

`user_id`, `account_enabled`, `last_sign_in` are mandatory. Enabled values accepted by the prototype include `true`, `1`, `yes`, `y`, `enabled` and `active`.

### `privileged_accounts.csv`

`account_id`, `user_id`, `managed_in_pam`, `mfa_enabled`, `owner` are mandatory. Blank owner, false or blank PAM state and false or blank MFA state are treated as exceptions.

### `access_reviews.csv`

`review_id`, `subject_user_id`, `reviewer_user_id`, `due_date`, `review_status` are mandatory. Completed, complete, approved and closed are treated as completed states. A review is overdue when its due date is earlier than the assessment date and the status is not completed.

## Key engineering decisions

- **Deterministic rules before AI:** audit evidence must be repeatable. AI is unsuitable as the sole control-testing authority.
- **Fail-fast input validation:** malformed dates, missing columns and duplicate join keys stop the run instead of silently producing incomplete evidence.
- **No automated remediation:** this prototype detects and recommends. It does not disable or modify identities.
- **Analyst status is explicit:** all findings require human validation.
- **Synthetic-only public dataset:** the repo contains no real employee or privileged-account records.
