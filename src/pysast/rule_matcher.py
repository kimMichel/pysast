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

        if rule.pattern.node == "Import":
            return any(
                alias.name == rule.pattern.name
                for alias in node.names
            )

        if rule.pattern.node == "ImportFrom":
            if node.module != rule.pattern.module:
                return False

            return any(
                alias.name == rule.pattern.name
                for alias in node.names
            )

        return False