# Data dictionary

All example records are fictional. Replace them only with approved, synthetic or properly anonymised records when testing outside this public sample.

| File | Field | Purpose |
|---|---|---|
| `hr_users.csv` | `user_id` | Stable identity key used for the HR-to-directory join. |
| `hr_users.csv` | `employment_status` | Employment state used to identify terminated/inactive users. |
| `hr_users.csv` | `termination_date` | Effective date of termination, when supplied. |
| `directory_accounts.csv` | `user_id` | Directory identity key. |
| `directory_accounts.csv` | `account_enabled` | Whether the directory account is enabled. |
| `directory_accounts.csv` | `last_sign_in` | Last observed sign-in date, included as supporting evidence context. |
| `privileged_accounts.csv` | `account_id` | Unique privileged-account identifier. |
| `privileged_accounts.csv` | `user_id` | Identity associated with the privileged account. |
| `privileged_accounts.csv` | `platform` | Platform or technology where the privileged account exists. |
| `privileged_accounts.csv` | `managed_in_pam` | Whether the account is recorded as managed by PAM. |
| `privileged_accounts.csv` | `mfa_enabled` | Whether MFA is recorded as enabled. |
| `privileged_accounts.csv` | `owner` | Accountable technical or business owner. |
| `access_reviews.csv` | `review_id` | Unique review record identifier. |
| `access_reviews.csv` | `subject_user_id` | User whose access is being reviewed. |
| `access_reviews.csv` | `reviewer_user_id` | Identity recorded as the reviewer. |
| `access_reviews.csv` | `due_date` | Review due date in `YYYY-MM-DD` format. |
| `access_reviews.csv` | `completed_date` | Review completion date, if completed. |
| `access_reviews.csv` | `review_status` | Workflow status such as Pending or Completed. |
