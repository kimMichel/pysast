import ast

from pysast.models.rule import Rule

class RuleMatcher:
    def matches(self, rule: Rule, node: ast.AST) -> bool:
        if rule.pattern.node != type(node).__name__:
            return False

        if rule.pattern.node == "Call":
            if not isinstance(node.func, ast.Name):
                return False

            return node.func.id == rule.pattern.function

        return False