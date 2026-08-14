import ast

from pysast.models.rule import Rule
from pysast.rule_matcher import RuleMatcher

def test_should_match_call_node_against_rule():
    # Given
    code = "eval(user_input)"
    tree = ast.parse(code)

    node = tree.body[0].value

    rule = Rule(
        rule_id="python-eval",
        message="Avoid using eval()",
        node="Call",
        function="eval"
    )

    matcher = RuleMatcher()

    # When
    result = matcher.matches(rule, node)

    # Then
    assert result is True

def test_should_not_match_different_function():
    # Given
    code = "exec(user_input)"
    tree = ast.parse(code)

    node = tree.body[0].value

    rule = Rule(
        rule_id="python-eval",
        message="Avoid using eval()",
        node="Call",
        function="eval"
    )

    matcher = RuleMatcher()

    # When
    result = matcher.matches(rule, node)

    # Then
    assert result is False