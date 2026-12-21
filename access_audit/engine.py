"""Deterministic access-control tests over synthetic CSV exports.

The rule engine is authoritative for detection. Optional AI is used only later
for drafting analyst-facing wording; it never sets severity or closes findings.
"""

from __future__ import annotations

import csv
from dataclasses import asdict, dataclass
from datetime import date, datetime
from pathlib import Path
from typing import Any


class InputValidationError(ValueError):
    """Raised when source exports do not satisfy the expected data contract."""


@dataclass(frozen=True)
class Finding:
    finding_id: str
    test_id: str
    test_name: str
    severity: str
    subject_id: str
    summary: str
    evidence: str
    recommendation: str
    iso_27001_2022: str
    nist_csf_2_0: str
    source_file: str
    review_status: str = "PENDING_ANALYST_REVIEW"

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


REQUIRED_COLUMNS = {
    "hr_users.csv": {
        "user_id", "employment_status", "termination_date"
    },
    "directory_accounts.csv": {
        "user_id", "account_enabled", "last_sign_in"
    },
    "privileged_accounts.csv": {
        "account_id", "user_id", "managed_in_pam", "mfa_enabled", "owner"
    },
    "access_reviews.csv": {
        "review_id", "subject_user_id", "reviewer_user_id", "due_date", "review_status"
    },
}


def _read_csv(path: Path, required_columns: set[str]) -> list[dict[str, str]]:
    if not path.exists():
        raise InputValidationError(f"Required input file not found: {path.name}")
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        headers = set(reader.fieldnames or [])
        missing = sorted(required_columns - headers)
        if missing:
            raise InputValidationError(
                f"{path.name} is missing required column(s): {', '.join(missing)}"
            )
        return [
            {str(key).strip(): (value or "").strip() for key, value in row.items() if key}
            for row in reader
        ]


def load_inputs(data_dir: str | Path) -> dict[str, list[dict[str, str]]]:
    """Load and validate the four required source exports."""
    directory = Path(data_dir)
    return {
        filename: _read_csv(directory / filename, columns)
        for filename, columns in REQUIRED_COLUMNS.items()
    }


def _truthy(value: str) -> bool:
    return value.strip().lower() in {"true", "1", "yes", "y", "enabled", "active"}


def _is_terminated(row: dict[str, str], as_of: date) -> bool:
    status = row.get("employment_status", "").strip().lower()
    if status in {"terminated", "inactive", "separated", "leaver"}:
        return True
    termination_date = row.get("termination_date", "").strip()
    if termination_date:
        try:
            return date.fromisoformat(termination_date) <= as_of
        except ValueError as exc:
            raise InputValidationError(
                f"Invalid termination_date '{termination_date}' for user {row.get('user_id', 'unknown')}; use YYYY-MM-DD"
            ) from exc
    return False


def _parse_date(value: str, field: str, record_id: str) -> date:
    try:
        return date.fromisoformat(value)
    except ValueError as exc:
        raise InputValidationError(
            f"Invalid {field} '{value}' in record {record_id}; use YYYY-MM-DD"
        ) from exc


def _unique_index(rows: list[dict[str, str]], key: str, source: str) -> dict[str, dict[str, str]]:
    result: dict[str, dict[str, str]] = {}
    for row in rows:
        value = row.get(key, "").strip().lower()
        if not value:
            raise InputValidationError(f"Blank {key} value found in {source}")
        if value in result:
            raise InputValidationError(f"Duplicate {key} '{value}' found in {source}")
        result[value] = row
    return result


def run_access_tests(data_dir: str | Path, as_of: date | None = None) -> list[Finding]:
    """Execute six deterministic access governance tests.

    Tests:
      1. Terminated workforce users with enabled directory accounts.
      2. Privileged accounts without MFA.
      3. Privileged accounts not managed in the PAM vault.
      4. Access reviews that are overdue and not completed.
      5. Privileged accounts with no accountable owner.
      6. Access reviews performed by the access holder (self-review).
    """
    effective_date = as_of or date.today()
    inputs = load_inputs(data_dir)
    hr_rows = inputs["hr_users.csv"]
    directory_rows = inputs["directory_accounts.csv"]
    privileged_rows = inputs["privileged_accounts.csv"]
    review_rows = inputs["access_reviews.csv"]

    _unique_index(privileged_rows, "account_id", "privileged_accounts.csv")
    _unique_index(review_rows, "review_id", "access_reviews.csv")

    hr_by_user = _unique_index(hr_rows, "user_id", "hr_users.csv")
    directory_by_user = _unique_index(directory_rows, "user_id", "directory_accounts.csv")

    findings: list[Finding] = []

    # Test 1: join HR leaver status with the identity directory.
    for user_id, hr_row in hr_by_user.items():
        if not _is_terminated(hr_row, effective_date):
            continue
        directory_row = directory_by_user.get(user_id)
        if directory_row and _truthy(directory_row.get("account_enabled", "")):
            findings.append(Finding(
                finding_id=f"AC-LEAVER-{user_id.upper()}",
                test_id="AC-01",
                test_name="Terminated user with enabled directory account",
                severity="CRITICAL",
                subject_id=user_id.upper(),
                summary="A user recorded as terminated still has an enabled directory account.",
                evidence=(
                    f"HR employment_status={hr_row.get('employment_status', '') or 'blank'}; "
                    f"termination_date={hr_row.get('termination_date', '') or 'blank'}; "
                    f"directory account_enabled={directory_row.get('account_enabled', '')}; "
                    f"last_sign_in={directory_row.get('last_sign_in', 'not supplied')}."
                ),
                recommendation="Validate the termination record, disable the identity, revoke active sessions and tokens, and retain the approved deprovisioning evidence.",
                iso_27001_2022="A.5.18 Access rights; A.5.16 Identity management",
                nist_csf_2_0="PR.AA-01; PR.AA-05",
                source_file="hr_users.csv + directory_accounts.csv",
            ))

    # Test 2 and 3: privileged account posture.
    for row in privileged_rows:
        account_id = row.get("account_id", "").strip()
        user_id = row.get("user_id", "").strip()
        if not account_id or not user_id:
            raise InputValidationError("privileged_accounts.csv requires non-blank account_id and user_id")

        if not _truthy(row.get("mfa_enabled", "")):
            findings.append(Finding(
                finding_id=f"AC-MFA-{account_id.upper()}",
                test_id="AC-02",
                test_name="Privileged account without MFA",
                severity="HIGH",
                subject_id=account_id,
                summary="A privileged account does not have MFA recorded as enabled.",
                evidence=f"account_id={account_id}; user_id={user_id}; mfa_enabled={row.get('mfa_enabled', '') or 'blank'}.",
                recommendation="Enforce phishing-resistant MFA where supported, verify enrollment, and retain the authentication-policy evidence.",
                iso_27001_2022="A.8.5 Secure authentication; A.8.2 Privileged access rights",
                nist_csf_2_0="PR.AA-03; PR.AA-05",
                source_file="privileged_accounts.csv",
            ))

        if not _truthy(row.get("managed_in_pam", "")):
            findings.append(Finding(
                finding_id=f"AC-PAM-{account_id.upper()}",
                test_id="AC-03",
                test_name="Privileged account not managed in PAM",
                severity="HIGH",
                subject_id=account_id,
                summary="A privileged account is not recorded as managed by the approved PAM platform.",
                evidence=f"account_id={account_id}; user_id={user_id}; managed_in_pam={row.get('managed_in_pam', '') or 'blank'}.",
                recommendation="Confirm whether the account requires privileged access. Onboard approved accounts into PAM, configure credential rotation and session controls, or document an approved exception with an owner and expiry.",
                iso_27001_2022="A.8.2 Privileged access rights; A.5.18 Access rights",
                nist_csf_2_0="PR.AA-05",
                source_file="privileged_accounts.csv",
            ))

        if not row.get("owner", "").strip():
            findings.append(Finding(
                finding_id=f"AC-OWNER-{account_id.upper()}",
                test_id="AC-05",
                test_name="Privileged account without an owner",
                severity="HIGH",
                subject_id=account_id,
                summary="A privileged account has no accountable business or technical owner recorded.",
                evidence=f"account_id={account_id}; user_id={user_id}; owner is blank.",
                recommendation="Assign an accountable owner, validate business justification and access scope, and include the account in periodic recertification.",
                iso_27001_2022="A.5.16 Identity management; A.5.18 Access rights; A.8.2 Privileged access rights",
                nist_csf_2_0="PR.AA-01; PR.AA-05",
                source_file="privileged_accounts.csv",
            ))

    # Test 4 and 6: access review timeliness and reviewer independence.
    for row in review_rows:
        review_id = row.get("review_id", "").strip()
        subject = row.get("subject_user_id", "").strip()
        reviewer = row.get("reviewer_user_id", "").strip()
        if not review_id or not subject:
            raise InputValidationError("access_reviews.csv requires non-blank review_id and subject_user_id")

        status = row.get("review_status", "").strip().lower()
        if status not in {"completed", "complete", "approved", "closed"}:
            due_date = _parse_date(row.get("due_date", ""), "due_date", review_id)
            if due_date < effective_date:
                days_overdue = (effective_date - due_date).days
                findings.append(Finding(
                    finding_id=f"AC-REVIEW-OVERDUE-{review_id.upper()}",
                    test_id="AC-04",
                    test_name="Access review overdue",
                    severity="HIGH" if days_overdue > 30 else "MEDIUM",
                    subject_id=subject,
                    summary="An access review passed its due date and is not marked completed.",
                    evidence=f"review_id={review_id}; subject_user_id={subject}; due_date={due_date.isoformat()}; status={status or 'blank'}; days_overdue={days_overdue}.",
                    recommendation="Complete the review, record the reviewer decision and evidence, and escalate overdue reviews according to the access governance policy.",
                    iso_27001_2022="A.5.18 Access rights",
                    nist_csf_2_0="PR.AA-05",
                    source_file="access_reviews.csv",
                ))

        if reviewer and reviewer.casefold() == subject.casefold():
            findings.append(Finding(
                finding_id=f"AC-SELF-REVIEW-{review_id.upper()}",
                test_id="AC-06",
                test_name="Access review self-review conflict",
                severity="MEDIUM",
                subject_id=subject,
                summary="The access holder is also recorded as the reviewer of their own access.",
                evidence=f"review_id={review_id}; subject_user_id={subject}; reviewer_user_id={reviewer}.",
                recommendation="Reassign the review to an independent manager or authorized reviewer and retain the revised approval record.",
                iso_27001_2022="A.5.3 Segregation of duties; A.5.18 Access rights",
                nist_csf_2_0="PR.AA-05",
                source_file="access_reviews.csv",
            ))

    return sorted(findings, key=lambda item: (item.severity, item.test_id, item.finding_id))


def summarize(findings: list[Finding]) -> dict[str, Any]:
    severities = {level: sum(1 for item in findings if item.severity == level)
                  for level in ("CRITICAL", "HIGH", "MEDIUM", "LOW")}
    tests = sorted({item.test_id for item in findings})
    return {
        "total_findings": len(findings),
        "severity_counts": severities,
        "tests_with_findings": tests,
        "tests_executed": 6,
        "review_status": "PENDING_ANALYST_REVIEW",
    }
