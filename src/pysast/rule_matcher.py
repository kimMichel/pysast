import ast

from pysast.models.rule import Rule

class RuleMatcher:
    def matches(self, rule: Rule, node: ast.AST) -> bool:
        if rule.pattern.node != type(node).__name__:
            return False

        if rule.pattern.node == "Call":
            if isinstance(node.func, ast.Name):
                if rule.pattern.module is not None:
                    return False

                if node.func.id != rule.pattern.function:
                    return False

            elif isinstance(node.func, ast.Attribute):
                if not isinstance(node.func.value, ast.Name):
                    return False

                if node.func.value.id != rule.pattern.module:
                    return False

                if node.func.attr != rule.pattern.function:
                    return False

            else:
                return False

            if rule.pattern.keyword is not None:
                for keyword in node.keywords:
                    if keyword.arg != rule.pattern.keyword.name:
                        continue

                    if (
                        isinstance(keyword.value, ast.Constant)
                        and keyword.value.value == rule.pattern.keyword.value
                    ):
                        return True

                return False

            if rule.pattern.argument is not None:
                position = rule.pattern.argument.position

                if position >= len(node.args):
                    return False

                argument_node = node.args[position]
                expected_node = rule.pattern.argument.node

                if (
                    expected_node is not None
                    and type(argument_node).__name__ != expected_node
                ):
                    return False

            return True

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

