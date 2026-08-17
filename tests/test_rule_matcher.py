import ast

from pysast.models.rule import Rule
from pysast.rule_matcher import RuleMatcher
from pysast.models.pattern import Pattern
from pysast.models.keyword_pattern import KeywordPattern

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

def test_should_match_import_from_node_against_rule():
    # Given
    code = "from subprocess import Popen"
    tree = ast.parse(code)

    node = tree.body[0]

    rule = Rule(
        rule_id="python-subprocess",
        message="Avoid importing Popen from subprocess",
        pattern=Pattern(
            node="ImportFrom",
            module="subprocess",
            name="Popen"
        )
    )

    matcher = RuleMatcher()

    # When
    result = matcher.matches(rule, node)

    # Then
    assert result is True

def test_should_not_match_different_import_from():
    # Given
    code = "from subprocess import PIPE"
    tree = ast.parse(code)

    node = tree.body[0]

    rule = Rule(
        rule_id="python-subprocess",
        message="Avoid importing Popen from subprocess",
        pattern=Pattern(
            node="ImportFrom",
            module="subprocess",
            name="Popen"
        )
    )

    matcher = RuleMatcher()

    # When
    result = matcher.matches(rule, node)

    # Then
    assert result is False

def test_should_match_import_from_when_target_is_not_first():
    # Given
    code = "from subprocess import PIPE, Popen"
    tree = ast.parse(code)

    node = tree.body[0]

    rule = Rule(
        rule_id="python-popen",
        message="Avoid importing Popen from subprocess",
        pattern=Pattern(
            node="ImportFrom",
            module="subprocess",
            name="Popen"
        )
    )

    matcher = RuleMatcher()

    # When
    result = matcher.matches(rule, node)

    # Then
    assert result is True

def test_should_match_module_function_call():
    # Given
    code = "subprocess.run(command)"
    tree = ast.parse(code)

    node = tree.body[0].value

    rule = Rule(
        rule_id="python-subprocess-run",
        message="Avoid subprocess.run",
        pattern=Pattern(
            node="Call",
            module="subprocess",
            function="run"
        )
    )

    matcher = RuleMatcher()

    # When
    result = matcher.matches(rule, node)

    # Then
    assert result is True

def test_should_not_match_different_module_function_call():
    # Given
    code = "os.run(command)"
    tree = ast.parse(code)

    node = tree.body[0].value

    rule = Rule(
        rule_id="python-subprocess-run",
        message="Avoid subprocess.run",
        pattern=Pattern(
            node="Call",
            module="subprocess",
            function="run"
        )
    )

    matcher = RuleMatcher()

    # When
    result = matcher.matches(rule, node)

    # Then
    assert result is False

def test_should_not_match_nested_attribute_as_module_function_call():
    # Given
    code = "foo.subprocess.run(command)"
    tree = ast.parse(code)

    node = tree.body[0].value

    rule = Rule(
        rule_id="python-subprocess-run",
        message="Avoid subprocess.run",
        pattern=Pattern(
            node="Call",
            module="subprocess",
            function="run"
        )
    )

    matcher = RuleMatcher()

    # When
    result = matcher.matches(rule, node)

    # Then
    assert result is False

def test_should_not_match_different_function_from_same_module():
    # Given
    code = "subprocess.Popen(command)"
    tree = ast.parse(code)

    node = tree.body[0].value

    rule = Rule(
        rule_id="python-subprocess-run",
        message="Avoid subprocess.run",
        pattern=Pattern(
            node="Call",
            module="subprocess",
            function="run"
        )
    )

    matcher = RuleMatcher()

    # When
    result = matcher.matches(rule, node)

    # Then
    assert result is False

def test_should_match_call_with_keyword_argument():
    # Given
    code = "subprocess.run(command, shell=True)"
    tree = ast.parse(code)

    node = tree.body[0].value

    rule = Rule(
        rule_id="python-subprocess-shell",
        message="Avoid subprocess.run with shell=True",
        pattern=Pattern(
            node="Call",
            module="subprocess",
            function="run",
            keyword=KeywordPattern(
                name="shell",
                value=True
            )
        )
    )

    matcher = RuleMatcher()

    # When
    result = matcher.matches(rule, node)

    # Then
    assert result is True

def test_should_not_match_call_with_different_keyword_value():
    # Given
    code = "subprocess.run(command, shell=False)"
    tree = ast.parse(code)

    node = tree.body[0].value

    rule = Rule(
        rule_id="python-subprocess-shell",
        message="Avoid subprocess.run with shell=True",
        pattern=Pattern(
            node="Call",
            module="subprocess",
            function="run",
            keyword=KeywordPattern(
                name="shell",
                value=True
            )
        )
    )

    matcher = RuleMatcher()

    # When
    result = matcher.matches(rule, node)

    # Then
    assert result is False

def test_should_not_match_call_without_required_keyword():
    # Given
    code = "subprocess.run(command)"
    tree = ast.parse(code)

    node = tree.body[0].value

    rule = Rule(
        rule_id="python-subprocess-shell",
        message="Avoid subprocess.run with shell=True",
        pattern=Pattern(
            node="Call",
            module="subprocess",
            function="run",
            keyword=KeywordPattern(
                name="shell",
                value=True
            )
        )
    )

    matcher = RuleMatcher()

    # When
    result = matcher.matches(rule, node)

    # Then
    assert result is False