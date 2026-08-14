import ast

from pysast.models.rule import Rule

class RuleMatcher:
    def matches(self, rule: Rule, node: ast.AST) -> bool:
        if rule.node != type(node).__name__:
            return False

        if rule.node == "Call":
            if not isinstance(node.func, ast.Name):
                return False

            return node.func.id == rule.function

        return False