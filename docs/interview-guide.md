# Interview guide: Access Control Testing & Audit Evidence Engine

## 45-second explanation

"I built a Python-based access governance testing prototype to reduce repetitive spreadsheet reconciliation across HR, directory, privileged-access and access-review exports. It runs six deterministic checks, produces evidence-backed findings, and maps them to selected ISO 27001:2022 and NIST CSF 2.0 references. I kept detection deterministic because audit tests need repeatable outcomes. I added an optional AI layer only to draft plain-language explanations and remediation suggestions. The AI cannot determine severity or close findings. The prototype uses synthetic data, writes machine-readable and analyst-readable reports, and includes unit tests and CI. It is a local CSV-based prototype, not a production integration."

## Why did you build it?

A common GRC activity is reconciling exports from different systems and repeating the same checks across review cycles. Examples include terminated users with active accounts, privileged accounts without MFA or PAM coverage, overdue reviews, missing owners and self-review conflicts. I wanted to demonstrate how I would convert control intent into testable rules instead of relying entirely on manual spreadsheet work.

## Is this GRC automation?

Yes. The automation is the repeatable execution of control tests, data validation, evidence capture, exception generation and report production. Python is the implementation language. It is not automation merely because it uses code: the value is that the business control objective has been translated into explicit, testable logic with traceable outputs.

## Why Python?

Python has a readable syntax, strong CSV/JSON support, straightforward integration options and a mature testing ecosystem. For a first prototype, the standard library is sufficient, which keeps setup and dependency risk low. If volumes grow, the rules can be moved behind a service/API and use a database or data platform without changing the control definitions.

## Why not let AI identify all the exceptions?

Because detection and severity should be deterministic, explainable and reproducible. The same data and rule version should produce the same finding. AI can help draft language, but it can hallucinate, misinterpret context or respond to malicious content inside an evidence field. I therefore isolate it from the rule engine and require analyst validation.

## Walk me through the processing

1. Read four synthetic export files.
2. Validate required columns, unique identity keys and date formats.
3. Join HR employment status to directory account status.
4. Evaluate privileged account MFA, PAM onboarding and ownership.
5. Evaluate review due dates and reviewer independence.
6. Create a finding object with ID, rule, severity, evidence, recommended action and control references.
7. Export JSON/CSV/Markdown/HTML.
8. Optionally generate AI wording drafts, while keeping every finding pending analyst review.

## What problem does this solve?

It reduces manual repetitive reconciliation, standardises the execution of a defined test set, makes evidence easier to review, and creates machine-readable exceptions that can be connected to ticketing or dashboards. It does not decide whether access is business-justified or replace control-owner judgement.

## Can it work in production?

The rule logic can form part of a production service, but this version is not production-ready. It needs authenticated read-only integrations, source freshness checks, schema versioning, secure evidence storage, SSO/RBAC, approval workflow, immutable logs, monitoring, exception handling, security testing and an approved change process. I would not give it permission to disable accounts in its first production release.

## How would you scale it for a team?

I would separate connectors, canonical data models, versioned rules, workflow, evidence storage and reporting. Multiple source adapters would normalise data into a common identity/access model. Each run would have an execution ID, source hashes and rule version. Findings would be assigned to analysts and owners, routed to case management, reviewed and closed with evidence. Role-based access and an immutable audit trail would support team usage.

## Likely follow-up questions

**How do you avoid false positives?** Validate source freshness and identity joins, support exception records, distinguish unknown from false, and require analysts to confirm findings against source systems and business context.

**What happens when HR says terminated but directory says enabled?** The engine flags the mismatch. The analyst confirms the HR event and identity mapping, checks approved exceptions and then initiates the organisation's established deprovisioning process. This tool does not disable the account.

**How do you test your code?** Unit tests cover each finding path, severity, invalid/missing inputs and review status. CI runs the tests on pushes and pull requests. A production version would add integration, regression, security and load tests.

**What is the most important design choice?** Separating deterministic control testing from optional AI drafting. It preserves reproducibility and avoids delegating audit conclusions to a generative model.

**What would you improve first?** Schema validation and reconciliation, source adapters, an exception/waiver model, and evidence metadata including source hash and rule version.

## Be precise in the interview

Say "I built a local CSV-based prototype using synthetic data." Do not say you integrated it with Entra ID, Active Directory, ARCON, ServiceNow or a production HRIS. Do not say it automatically disables accounts or certifies ISO compliance. Those are future integration steps.
