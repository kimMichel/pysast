from pysast.models.finding import Finding
from pysast.scanner import scan

def report_findings(findings: list[Finding]):
    for finding in findings:
        print(f"{finding.rule_id}: {finding.message} at line {finding.line}, column {finding.column}")