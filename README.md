# Access Control Testing & Audit Evidence Engine

A Python-based GRC automation prototype that runs six repeatable access-governance checks against synthetic HR, directory, privileged-account/PAM and access-review exports. It produces a structured findings register and an analyst-ready Markdown/HTML evidence report. An optional OpenAI Responses API step can draft plain-language findings and remediation wording, but it cannot set severity or approve/close findings.

> **Status:** Working prototype / portfolio project. All committed sample records are fictional. Do not use real employee, directory, PAM or audit records in this public demo.

## Problem being solved

Access reviews and privileged-access audits often require analysts to reconcile separate exports, repeat the same checks in spreadsheets, locate exceptions and manually prepare evidence. This prototype turns six common checks into deterministic, repeatable rules with traceable evidence fields. It reduces repetitive checking and makes the test logic reviewable. It does not replace the control owner, auditor or formal access certification.

## What it tests

| Test ID | Check | Input data | Indicative control mapping |
|---|---|---|---|
| AC-01 | Terminated HR users who still have enabled directory accounts | HR + directory | ISO/IEC 27001:2022 A.5.16, A.5.18; NIST CSF 2.0 PR.AA-01, PR.AA-05 |
| AC-02 | Privileged accounts without MFA recorded as enabled | PAM / privileged-account export | A.8.2, A.8.5; PR.AA-03, PR.AA-05 |
| AC-03 | Privileged accounts not recorded as managed in PAM | PAM / privileged-account export | A.5.18, A.8.2; PR.AA-05 |
| AC-04 | Access reviews past due and not completed | Access-review export | A.5.18; PR.AA-05 |
| AC-05 | Privileged accounts with no accountable owner | PAM / privileged-account export | A.5.16, A.5.18, A.8.2; PR.AA-01, PR.AA-05 |
| AC-06 | Access review where reviewer and subject are the same person | Access-review export | A.5.3, A.5.18; PR.AA-05 |

Framework references are indicative cross-mappings. Confirm applicability against the organisation's Statement of Applicability, policy wording, control design and audit scope before using them in an assurance conclusion.

## Architecture

```mermaid
flowchart TD
    A[HR export CSV] --> E[Input validation and normalisation]
    B[Directory export CSV] --> E
    C[Privileged / PAM export CSV] --> E
    D[Access review export CSV] --> E
    E --> F[Six deterministic rule tests]
    F --> G[Findings register with evidence and mappings]
    G --> H[JSON and CSV outputs]
    G --> I[Markdown and HTML audit report]
    G -. optional synthetic-data draft .-> J[OpenAI Responses API]
    J --> K[Draft wording only, analyst must validate]
```

## Repository structure

```text
access-control-audit-engine/
├── access_audit/
│   ├── engine.py          # schemas, joins and six deterministic checks
│   ├── ai_assist.py       # optional AI wording, isolated from rule engine
│   ├── reporting.py       # JSON, CSV, Markdown and HTML output
│   └── cli.py             # command-line interface
├── data/sample/           # fictional input exports
├── tests/                 # automated unit tests
├── docs/                  # architecture, mapping and interview notes
├── .github/workflows/     # CI test workflow
└── README.md
```

## Run locally

Requires Python 3.10 or later. The core engine uses the Python standard library.

### 1. Create and activate a virtual environment

Windows PowerShell:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Run the sample assessment

Run these commands from the repository root: 

```bash
python -m access_audit.cli --data-dir data/sample --as-of 2026-12-21 --output-dir output
```

The assessment date is explicit so sample results are reproducible. For a new dataset, change the date to the intended assessment date.

### 3. Review the generated evidence

The `output/` folder contains:

- `findings.json`: machine-readable findings and summary.
- `findings.csv`: findings register suitable for analyst review.
- `audit_report.md`: readable report for review and version control.
- `audit_report.html`: browser-viewable report.

### 4. Run the tests

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

## Optional AI drafting

AI is optional. The six detection rules always run locally and deterministically. To enable AI wording drafts, install the optional dependencies, create a local `.env` file from `.env.example`, and supply your own API key in that local file. Then run:

```bash
python -m pip install -r requirements-ai.txt
python -m access_audit.cli --data-dir data/sample --as-of 2026-12-21 --output-dir output --ai-drafts
```

Only use the fictional sample data for the public demonstration. The AI layer receives finding evidence to draft wording. The rule engine remains the source of truth for detection, severity and framework references. AI output is marked `DRAFT_REQUIRES_ANALYST_VALIDATION`. Never send production identity, HR, privileged-account or audit data to an external model unless the organisation has explicitly approved the provider, data flow, retention and contractual safeguards.

## Scoring and severity logic

The prototype uses explicit rule-based severity assignments, not an AI-generated score. An enabled account for a terminated user is Critical. Privileged MFA, PAM onboarding and owner gaps are High. Overdue reviews are Medium or High depending on whether they are more than 30 days overdue. Self-review is Medium. These are portfolio defaults, not a universal corporate risk methodology. A real organisation should tune them to its approved risk taxonomy and policy.

## Production-readiness boundary

This version reads CSV exports and writes local reports. It does not connect to HRIS, Entra ID, Active Directory, ARCON or another PAM product; it does not disable accounts; it does not create ServiceNow tickets; and it does not maintain approvals or immutable audit logs. A production build would add authenticated read-only connectors, schema/version management, source freshness checks, RBAC, secure storage, evidence retention, signed run metadata, analyst review/override, ticketing integration, monitoring, access logging and controlled deployment. See [`docs/production-roadmap.md`](docs/production-roadmap.md).

## Limitations and responsible use

- Findings are exceptions in supplied exports, not proof of a policy violation.
- Missing or stale source records can create false positives or false negatives.
- A directory account may have approved compensating controls or a documented exception.
- Framework mappings must be validated by a control owner.
- Synthetic data only. No customer, employer or personal data is included.

## Demonstration result

View the [generated HTML report](docs/demo/audit_report.html), [Markdown report](docs/demo/audit_report.md) or [JSON findings](docs/demo/findings.json) without running the project.


With the committed fictional dataset and assessment date `2026-12-21`, the engine executes six tests and generates eight findings: one Critical, six High and one Medium. The count is a demonstration of the sample input, not a benchmark of control effectiveness.

## Author

Shreyash Kashikar | Cybersecurity, Technical GRC and Security Automation
