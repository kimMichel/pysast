import ast

from pysast.models.rule import Rule
from pysast.rule_matcher import RuleMatcher
from pysast.models.pattern import Pattern

def test_should_match_call_node_against_rule():
    # Given
    code = "eval(user_input)"
    tree = ast.parse(code)

    node = tree.body[0].value

    rule = Rule(
        rule_id="python-eval",
        message="Avoid using eval()",
        pattern=Pattern(
            node="Call",
            function="eval"
        )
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
        pattern=Pattern(
            node="Call",
            function="eval"
        )
    )

    matcher = RuleMatcher()

    # When
    result = matcher.matches(rule, node)

    # Then
    assert result is False

def test_should_match_import_node_against_rule():
    # Given
    code = "import subprocess"
    tree = ast.parse(code)

    node = tree.body[0]

    rule = Rule(
        rule_id="python-subprocess",
        message="Avoid importing subprocess",
        pattern=Pattern(
            node="Import",
            name="subprocess"
        )
    )

    matcher = RuleMatcher()

    # When
    result = matcher.matches(rule, node)

    # Then
    assert result is True

def test_should_not_match_different_import():
    # Given
    code = "import os"
    tree = ast.parse(code)

    node = tree.body[0]

    rule = Rule(
        rule_id="python-subprocess",
        message="Avoid importing subprocess",
        pattern=Pattern(
            node="Import",
            name="subprocess"
        )
    )

    matcher = RuleMatcher()

    # When
    result = matcher.matches(rule, node)

    # Then
    assert result is False

def test_should_match_import_when_target_is_not_first():
    # Given
    code = "import os, subprocess"
    tree = ast.parse(code)

    node = tree.body[0]

    rule = Rule(
        rule_id="python-subprocess",
        message="Avoid importing subprocess",
        pattern=Pattern(
            node="Import",
            name="subprocess"
        )
    )

    matcher = RuleMatcher()

    # When
    result = matcher.matches(rule, node)

    # Then
    assert result is True