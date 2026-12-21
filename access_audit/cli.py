"""Command-line entry point."""

from __future__ import annotations

import argparse
from datetime import date
import json
from pathlib import Path
import sys

from .engine import InputValidationError, run_access_tests, summarize
from .reporting import write_reports


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="access-audit",
        description="Run six deterministic access governance checks against CSV exports.",
    )
    parser.add_argument("--data-dir", default="data/sample", help="Folder containing the four required CSV exports.")
    parser.add_argument("--output-dir", default="output", help="Folder where reports will be written.")
    parser.add_argument("--as-of", default=date.today().isoformat(), help="Assessment date in YYYY-MM-DD format.")
    parser.add_argument("--ai-drafts", action="store_true", help="Optionally send synthetic finding data to the configured OpenAI API for wording drafts.")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        assessment_date = date.fromisoformat(args.as_of)
        findings = run_access_tests(args.data_dir, as_of=assessment_date)
        ai_drafts = {}
        if args.ai_drafts:
            from .ai_assist import draft_finding_language
            ai_drafts = draft_finding_language([item.to_dict() for item in findings])
        paths = write_reports(findings, args.output_dir, ai_drafts, args.as_of)
    except (InputValidationError, ValueError, RuntimeError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(summarize(findings), indent=2))
    print("\nReports written:")
    for name, path in paths.items():
        print(f"  {name}: {Path(path).resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
