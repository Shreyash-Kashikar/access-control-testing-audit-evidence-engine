from datetime import date
from pathlib import Path

import pytest

from access_audit.engine import InputValidationError, load_inputs, run_access_tests, summarize

DATA = Path(__file__).parents[1] / "data" / "sample"


def test_engine_executes_all_six_control_tests_and_finds_expected_exceptions():
    findings = run_access_tests(DATA, as_of=date(2026, 12, 21))
    test_ids = {item.test_id for item in findings}
    assert test_ids == {"AC-01", "AC-02", "AC-03", "AC-04", "AC-05", "AC-06"}
    assert any(item.finding_id == "AC-LEAVER-U1002" for item in findings)
    assert any(item.finding_id == "AC-MFA-PA-002" for item in findings)
    assert any(item.finding_id == "AC-PAM-PA-002" for item in findings)
    assert any(item.finding_id == "AC-REVIEW-OVERDUE-REV-003" for item in findings)
    assert any(item.finding_id == "AC-OWNER-PA-002" for item in findings)
    assert any(item.finding_id == "AC-SELF-REVIEW-REV-002" for item in findings)


def test_findings_remain_pending_analyst_review():
    findings = run_access_tests(DATA, as_of=date(2026, 12, 21))
    assert all(item.review_status == "PENDING_ANALYST_REVIEW" for item in findings)


def test_summary_counts_findings():
    findings = run_access_tests(DATA, as_of=date(2026, 12, 21))
    summary = summarize(findings)
    assert summary["tests_executed"] == 6
    assert summary["total_findings"] == len(findings)
    assert summary["severity_counts"]["CRITICAL"] >= 1


def test_missing_input_file_is_a_clear_error(tmp_path):
    with pytest.raises(InputValidationError, match="Required input file not found"):
        load_inputs(tmp_path)


def test_bad_date_is_rejected(tmp_path):
    for file_name in ["hr_users.csv", "directory_accounts.csv", "privileged_accounts.csv", "access_reviews.csv"]:
        source = DATA / file_name
        (tmp_path / file_name).write_text(source.read_text(encoding="utf-8"), encoding="utf-8")
    path = tmp_path / "access_reviews.csv"
    path.write_text(path.read_text(encoding="utf-8").replace("2026-11-01", "not-a-date"), encoding="utf-8")
    with pytest.raises(InputValidationError, match="Invalid due_date"):
        run_access_tests(tmp_path, as_of=date(2026, 12, 21))
