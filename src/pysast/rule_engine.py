import ast
from pysast.models.finding import Finding
from pysast.models.rule import Rule
from pysast.rule_matcher import RuleMatcher

class RuleEngine(ast.NodeVisitor):
    def __init__(self, rules: list[Rule], matcher: RuleMatcher):
        self.findings: list[Finding] = []
        self.rules = rules
        self.matcher = matcher

    def generic_visit(self, node):
        for rule in self.rules:
            if self.matcher.matches(rule, node):
                finding = Finding(
                    rule_id=rule.rule_id,
                    message=rule.message,
                    line=node.lineno,
                    column=node.col_offset
                )
                self.findings.append(finding)

        super().generic_visit(node)