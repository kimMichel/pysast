import ast
from pysast.models.finding import Finding
from pysast.models.rule import Rule

class RuleEngine(ast.NodeVisitor):
    def __init__(self, rules: list[Rule]):
        self.findings: list[Finding] = []
        self.rules = rules
        

    def visit_Call(self, node):
        for rule in self.rules:
            if (
                rule.node == "Call"
                and isinstance(node.func, ast.Name)
                and node.func.id == rule.function
            ):
                finding = Finding(
                    rule_id=rule.rule_id,
                    message=rule.message,
                    line=node.lineno,
                    column=node.col_offset
                )
                self.findings.append(finding)
        self.generic_visit(node)