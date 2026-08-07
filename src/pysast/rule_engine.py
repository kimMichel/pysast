import ast
from pysast.models.finding import Finding

class RuleEngine(ast.NodeVisitor):
    def __init__(self):
        self.findings = []
        self.rules = [
            {
                "rule_id": "python-eval",
                "function": "eval",
                "message": "Avoid using eval()"
            }
        ]
        

    def visit_Call(self, node):
        for rule in self.rules:
            if isinstance(node.func, ast.Name) and node.func.id == rule["function"]:
                finding = Finding(
                    rule_id=rule["rule_id"],
                    message=rule["message"],
                    line=node.lineno,
                    column=node.col_offset
                )
                self.findings.append(finding)
        self.generic_visit(node)