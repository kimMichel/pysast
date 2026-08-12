import argparse
import sys

from pathlib import Path
from pysast.models.finding import Finding
from pysast.scanner import scan

def report_findings(findings: list[Finding]):
    for finding in findings:
        print(f"{finding.rule_id}: {finding.message} at line {finding.line}, column {finding.column}")

def main(args=None):
    parser = argparse.ArgumentParser()

    parser.add_argument("source_file")
    parser.add_argument("--rules", required=True)

    parsed_args = parser.parse_args(args)

    try:
        findings = scan(
            Path(parsed_args.source_file),
            Path(parsed_args.rules)
        )
    except FileNotFoundError:
        print(
            f"Error: file '{parsed_args.source_file}' was not found.",
            file=sys.stderr
        )
        raise SystemExit(1)

    report_findings(findings)