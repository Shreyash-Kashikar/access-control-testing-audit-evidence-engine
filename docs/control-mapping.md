# Control mapping rationale

This file explains the intended relationship between each automated test and selected control references. It is not a compliance statement or an assertion that a tool can certify an organisation.

| Rule | Security objective | ISO/IEC 27001:2022 Annex A references | NIST CSF 2.0 references | Why the mapping is relevant |
|---|---|---|---|---|
| AC-01 | Remove access promptly when a worker leaves | A.5.16 Identity management; A.5.18 Access rights | PR.AA-01; PR.AA-05 | Identity lifecycle and access-right changes need to follow approved joiner/mover/leaver processes. |
| AC-02 | Require strong authentication for privileged access | A.8.2 Privileged access rights; A.8.5 Secure authentication | PR.AA-03; PR.AA-05 | Privileged identities require appropriately strong authentication and controlled permissions. |
| AC-03 | Govern privileged credentials and sessions | A.5.18 Access rights; A.8.2 Privileged access rights | PR.AA-05 | PAM helps enforce controlled provisioning, credential protection, privileged access and monitoring. |
| AC-04 | Perform periodic access recertification on time | A.5.18 Access rights | PR.AA-05 | Access permissions and entitlements must be reviewed and adjusted under approved processes. |
| AC-05 | Maintain accountability for privileged identities | A.5.16 Identity management; A.5.18 Access rights; A.8.2 Privileged access rights | PR.AA-01; PR.AA-05 | Identity ownership enables access justification, recertification, incident follow-up and accountability. |
| AC-06 | Enforce independent access review | A.5.3 Segregation of duties; A.5.18 Access rights | PR.AA-05 | A person should not be the sole approver of their own access where policy requires independent review. |

## What this mapping does not prove

A mapping does not establish that a control is fully implemented, operating effectively or applicable. Before using it in an enterprise audit, confirm: (1) the control statement and organisational policy, (2) scope and applicability, (3) evidence quality and freshness, (4) approved exceptions and compensating controls, (5) the organisation's Statement of Applicability, and (6) the specific NIST CSF profile or target outcome.

## Reference sources

- [NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework) and [CSF 2.0 Core publication](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf). In particular, PR.AA-01 covers identity and credential management, PR.AA-03 covers authentication, and PR.AA-05 covers access permissions, entitlements, authorisations, review, least privilege and separation of duties.
- [ISO/IEC 27001:2022 official standard page](https://www.iso.org/standard/27001). Use the licensed standard and the organisation's Statement of Applicability to validate exact control wording and applicability.
