# Production roadmap

## Current prototype

- Local CSV ingestion.
- Six deterministic control tests.
- Local JSON, CSV, Markdown and HTML evidence outputs.
- Optional external AI draft generation.
- Unit tests and GitHub Actions test workflow.

## Phase 1: Harden the data pipeline

- Publish versioned CSV/JSON schemas and per-source adapters.
- Add data freshness, duplicate, missing-record and reconciliation checks.
- Add signed run metadata: execution ID, timestamp, source file hashes, rule version and assessment date.
- Add a test dataset with edge cases such as rehires, shared IDs, service accounts, emergency accounts and approved exceptions.

## Phase 2: Enterprise integration

- Build read-only integrations for HRIS, Entra ID/Active Directory, PAM and access-review systems.
- Use a managed service identity or secrets vault rather than embedded credentials.
- Apply least-privilege scopes, API throttling, paging, retry logic and source API version controls.
- Store evidence in an approved repository with encryption, retention and deletion policies.

## Phase 3: Analyst workflow

- Add SSO, RBAC and role separation for analyst, control owner, approver and auditor.
- Add finding triage, false-positive rationale, compensating control, owner, due date and closure evidence.
- Require approval for severity changes and closures.
- Integrate with ServiceNow or another case-management platform using an idempotent ticketing workflow.
- Maintain immutable activity logs and report history.

## Phase 4: Governed AI assistance

- Use approved enterprise AI endpoints with data processing terms and retention controls.
- Minimise or pseudonymise evidence before model submission.
- Apply strict structured output validation and prompt-injection-resistant data/instruction separation.
- Evaluate model outputs against an analyst-reviewed test set.
- Track hallucination rate, unsupported recommendations, analyst acceptance and edit rate.
- Require human approval for every generated statement included in formal audit evidence.

## Phase 5: Operational reliability

- Package as a container or managed service.
- Add scheduled runs, monitoring, alerting, backup and disaster recovery.
- Add performance/load tests and disaster recovery exercises.
- Establish change management for rules, mappings, schemas and scoring thresholds.
- Conduct security testing, threat modelling and independent code review before production release.

## Production decision gate

The prototype is not production-ready. It should not be connected to live identity systems or allowed to modify accounts until the organisation approves the architecture, data handling, control logic, security design, operating model and testing evidence.
