"""Report exporters for machine-readable and human-readable audit evidence."""

from __future__ import annotations

import csv
import html
import json
from pathlib import Path
from typing import Any

from .engine import Finding, summarize


def write_reports(findings: list[Finding], output_dir: str | Path,
                  ai_drafts: dict[str, dict[str, str]] | None = None,
                  as_of: str = "") -> dict[str, Path]:
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    ai_drafts = ai_drafts or {}
    records: list[dict[str, Any]] = []
    for finding in findings:
        record = finding.to_dict()
        record.update(ai_drafts.get(finding.finding_id, {}))
        records.append(record)

    json_path = out / "findings.json"
    json_path.write_text(json.dumps({
        "project": "Access Control Testing & Audit Evidence Engine",
        "as_of": as_of,
        "summary": summarize(findings),
        "findings": records,
    }, indent=2), encoding="utf-8")

    csv_path = out / "findings.csv"
    fieldnames = list(records[0].keys()) if records else [
        "finding_id", "test_id", "test_name", "severity", "subject_id", "summary",
        "evidence", "recommendation", "iso_27001_2022", "nist_csf_2_0",
        "source_file", "review_status",
    ]
    with csv_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(records)

    summary = summarize(findings)
    lines = [
        "# Access Control Testing & Audit Evidence Engine",
        "",
        f"**Assessment date:** {as_of or 'Not supplied'}  ",
        "**Status:** Pending analyst review. This report is generated from synthetic sample data.",
        "",
        "## Executive summary",
        "",
        f"- Tests executed: {summary['tests_executed']}",
        f"- Findings generated: {summary['total_findings']}",
        f"- Critical: {summary['severity_counts']['CRITICAL']}",
        f"- High: {summary['severity_counts']['HIGH']}",
        f"- Medium: {summary['severity_counts']['MEDIUM']}",
        f"- Low: {summary['severity_counts']['LOW']}",
        "",
        "## Findings",
        "",
    ]
    if not records:
        lines.append("No exceptions were detected in the supplied sample data. This does not prove that all access is appropriate.")
    for item in records:
        lines.extend([
            f"### {item['finding_id']} | {item['severity']} | {item['test_name']}",
            "",
            f"**Subject:** `{item['subject_id']}`  ",
            f"**Observation:** {item['summary']}  ",
            f"**Evidence:** {item['evidence']}  ",
            f"**Suggested remediation:** {item['recommendation']}  ",
            f"**ISO/IEC 27001:2022 mapping:** {item['iso_27001_2022']}  ",
            f"**NIST CSF 2.0 mapping:** {item['nist_csf_2_0']}  ",
        ])
        if item.get("plain_language_explanation"):
            lines.append(f"**AI explanation draft:** {item['plain_language_explanation']}  ")
            lines.append(f"**AI remediation draft:** {item.get('remediation_draft', '')}  ")
            lines.append("**AI status:** Draft only. Analyst validation required.  ")
        lines.extend([f"**Workflow status:** {item['review_status']}", ""])
    lines.extend([
        "## Important interpretation note",
        "",
        "These checks identify exceptions in the supplied exports. They do not independently establish a policy violation, prove exploitability, or replace business-owner validation. Framework mappings are indicative cross-references and must be confirmed against the organisation's Statement of Applicability, policies and control design.",
        "",
    ])
    md_path = out / "audit_report.md"
    md_path.write_text("\n".join(lines), encoding="utf-8")

    html_path = out / "audit_report.html"
    rows = []
    for item in records:
        rows.append(
            "<tr>" + "".join(
                f"<td>{html.escape(str(item.get(key, '')))}</td>"
                for key in ("finding_id", "severity", "test_name", "subject_id", "summary", "evidence", "recommendation", "review_status")
            ) + "</tr>"
        )
    html_doc = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Access Control Audit Report</title><style>
body{{font:15px/1.5 Arial,sans-serif;margin:32px;color:#172033;background:#f7f8fb}}main{{max-width:1200px;margin:auto;background:white;padding:28px;border-radius:12px}}h1{{margin-top:0}}.metrics{{display:flex;gap:12px;flex-wrap:wrap}}.metric{{padding:12px 16px;background:#eef2f7;border-radius:8px}}.table-wrap{{overflow-x:auto}}table{{border-collapse:collapse;width:100%;font-size:13px}}th,td{{border:1px solid #d9dee8;padding:9px;text-align:left;vertical-align:top}}th{{background:#eef2f7}}.note{{background:#fff6df;padding:12px;border-left:4px solid #d69e2e}}
</style></head><body><main><h1>Access Control Testing &amp; Audit Evidence Engine</h1>
<p>Assessment date: {html.escape(as_of or 'Not supplied')} | Status: Pending analyst review | Synthetic sample data</p>
<div class="metrics"><div class="metric">Tests: {summary['tests_executed']}</div><div class="metric">Findings: {summary['total_findings']}</div><div class="metric">Critical: {summary['severity_counts']['CRITICAL']}</div><div class="metric">High: {summary['severity_counts']['HIGH']}</div><div class="metric">Medium: {summary['severity_counts']['MEDIUM']}</div></div>
<h2>Findings register</h2><div class="table-wrap"><table><thead><tr><th>ID</th><th>Severity</th><th>Test</th><th>Subject</th><th>Observation</th><th>Evidence</th><th>Remediation</th><th>Status</th></tr></thead><tbody>{''.join(rows)}</tbody></table></div>
<p class="note">Exceptions require analyst and control-owner validation. Framework references are indicative mappings, not an automated compliance opinion.</p>
</main></body></html>"""
    html_path.write_text(html_doc, encoding="utf-8")
    return {"json": json_path, "csv": csv_path, "markdown": md_path, "html": html_path}
