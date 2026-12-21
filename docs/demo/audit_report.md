# Access Control Testing & Audit Evidence Engine

**Assessment date:** 2026-12-21  
**Status:** Pending analyst review. This report is generated from synthetic sample data.

## Executive summary

- Tests executed: 6
- Findings generated: 8
- Critical: 1
- High: 6
- Medium: 1
- Low: 0

## Findings

### AC-LEAVER-U1002 | CRITICAL | Terminated user with enabled directory account

**Subject:** `U1002`  
**Observation:** A user recorded as terminated still has an enabled directory account.  
**Evidence:** HR employment_status=Terminated; termination_date=2026-10-15; directory account_enabled=true; last_sign_in=2026-10-14.  
**Suggested remediation:** Validate the termination record, disable the identity, revoke active sessions and tokens, and retain the approved deprovisioning evidence.  
**ISO/IEC 27001:2022 mapping:** A.5.18 Access rights; A.5.16 Identity management  
**NIST CSF 2.0 mapping:** PR.AA-01; PR.AA-05  
**Workflow status:** PENDING_ANALYST_REVIEW

### AC-MFA-PA-002 | HIGH | Privileged account without MFA

**Subject:** `PA-002`  
**Observation:** A privileged account does not have MFA recorded as enabled.  
**Evidence:** account_id=PA-002; user_id=U1002; mfa_enabled=false.  
**Suggested remediation:** Enforce phishing-resistant MFA where supported, verify enrollment, and retain the authentication-policy evidence.  
**ISO/IEC 27001:2022 mapping:** A.8.5 Secure authentication; A.8.2 Privileged access rights  
**NIST CSF 2.0 mapping:** PR.AA-03; PR.AA-05  
**Workflow status:** PENDING_ANALYST_REVIEW

### AC-MFA-PA-003 | HIGH | Privileged account without MFA

**Subject:** `PA-003`  
**Observation:** A privileged account does not have MFA recorded as enabled.  
**Evidence:** account_id=PA-003; user_id=U1004; mfa_enabled=false.  
**Suggested remediation:** Enforce phishing-resistant MFA where supported, verify enrollment, and retain the authentication-policy evidence.  
**ISO/IEC 27001:2022 mapping:** A.8.5 Secure authentication; A.8.2 Privileged access rights  
**NIST CSF 2.0 mapping:** PR.AA-03; PR.AA-05  
**Workflow status:** PENDING_ANALYST_REVIEW

### AC-PAM-PA-002 | HIGH | Privileged account not managed in PAM

**Subject:** `PA-002`  
**Observation:** A privileged account is not recorded as managed by the approved PAM platform.  
**Evidence:** account_id=PA-002; user_id=U1002; managed_in_pam=false.  
**Suggested remediation:** Confirm whether the account requires privileged access. Onboard approved accounts into PAM, configure credential rotation and session controls, or document an approved exception with an owner and expiry.  
**ISO/IEC 27001:2022 mapping:** A.8.2 Privileged access rights; A.5.18 Access rights  
**NIST CSF 2.0 mapping:** PR.AA-05  
**Workflow status:** PENDING_ANALYST_REVIEW

### AC-PAM-PA-003 | HIGH | Privileged account not managed in PAM

**Subject:** `PA-003`  
**Observation:** A privileged account is not recorded as managed by the approved PAM platform.  
**Evidence:** account_id=PA-003; user_id=U1004; managed_in_pam=false.  
**Suggested remediation:** Confirm whether the account requires privileged access. Onboard approved accounts into PAM, configure credential rotation and session controls, or document an approved exception with an owner and expiry.  
**ISO/IEC 27001:2022 mapping:** A.8.2 Privileged access rights; A.5.18 Access rights  
**NIST CSF 2.0 mapping:** PR.AA-05  
**Workflow status:** PENDING_ANALYST_REVIEW

### AC-REVIEW-OVERDUE-REV-003 | HIGH | Access review overdue

**Subject:** `U1005`  
**Observation:** An access review passed its due date and is not marked completed.  
**Evidence:** review_id=REV-003; subject_user_id=U1005; due_date=2026-11-01; status=pending; days_overdue=50.  
**Suggested remediation:** Complete the review, record the reviewer decision and evidence, and escalate overdue reviews according to the access governance policy.  
**ISO/IEC 27001:2022 mapping:** A.5.18 Access rights  
**NIST CSF 2.0 mapping:** PR.AA-05  
**Workflow status:** PENDING_ANALYST_REVIEW

### AC-OWNER-PA-002 | HIGH | Privileged account without an owner

**Subject:** `PA-002`  
**Observation:** A privileged account has no accountable business or technical owner recorded.  
**Evidence:** account_id=PA-002; user_id=U1002; owner is blank.  
**Suggested remediation:** Assign an accountable owner, validate business justification and access scope, and include the account in periodic recertification.  
**ISO/IEC 27001:2022 mapping:** A.5.16 Identity management; A.5.18 Access rights; A.8.2 Privileged access rights  
**NIST CSF 2.0 mapping:** PR.AA-01; PR.AA-05  
**Workflow status:** PENDING_ANALYST_REVIEW

### AC-SELF-REVIEW-REV-002 | MEDIUM | Access review self-review conflict

**Subject:** `U1004`  
**Observation:** The access holder is also recorded as the reviewer of their own access.  
**Evidence:** review_id=REV-002; subject_user_id=U1004; reviewer_user_id=U1004.  
**Suggested remediation:** Reassign the review to an independent manager or authorized reviewer and retain the revised approval record.  
**ISO/IEC 27001:2022 mapping:** A.5.3 Segregation of duties; A.5.18 Access rights  
**NIST CSF 2.0 mapping:** PR.AA-05  
**Workflow status:** PENDING_ANALYST_REVIEW

## Important interpretation note

These checks identify exceptions in the supplied exports. They do not independently establish a policy violation, prove exploitability, or replace business-owner validation. Framework mappings are indicative cross-references and must be confirmed against the organisation's Statement of Applicability, policies and control design.
