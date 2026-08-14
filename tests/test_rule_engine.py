from pysast.parser import parse
from pysast.models.finding import Finding
from pysast.rule_engine import RuleEngine
from pysast.models.rule import Rule
from pysast.rule_matcher import RuleMatcher
from pysast.models.pattern import Pattern

def test_should_report_finding_for_eval_is_used():
    # Given
    code = "eval(user_input)"

    ast_tree = parse(code)

    rules = [
        Rule(
            rule_id="python-eval",
            message="Avoid using eval()",
            pattern=Pattern(node="Call", function="eval")
        )
    ]

    matcher = RuleMatcher()

    engine = RuleEngine(rules=rules, matcher=matcher)

    # When
    engine.visit(ast_tree)

    # Then
    assert engine.findings == [
        Finding(
            rule_id="python-eval",
            message="Avoid using eval()",
            line=1,
            column=0
        )
    ]

def test_should_report_findings_for_all_eval_calls():
    # Given
    code = """
eval(user_input)
eval(admin_input)
"""

    # When
    ast_tree = parse(code)

    rules = [
        Rule(
            rule_id="python-eval",
            message="Avoid using eval()",
            pattern=Pattern(node="Call", function="eval")
        )
    ]

    engine = RuleEngine(rules=rules, matcher=RuleMatcher())
    engine.visit(ast_tree)

    # Then
    assert engine.findings == [
        Finding(
            rule_id="python-eval",
            message="Avoid using eval()",
            line=2,
            column=0
        ),
        Finding(
            rule_id="python-eval",
            message="Avoid using eval()",
            line=3,
            column=0
        )
    ]

def test_should_not_report_finding_if_found_nothing():
    # Given
    code = "print('Hello, world!')"

    # When
    ast_tree = parse(code)

    rules = [
        Rule(
            rule_id="python-eval",
            message="Avoid using eval()",
            pattern=Pattern(node="Call", function="eval")
        )
    ]

    engine = RuleEngine(rules=rules, matcher=RuleMatcher())
    engine.visit(ast_tree)

    # Then
    assert engine.findings == []

def test_should_not_report_finding_for_attribute_call():
    # Given
    code = "obj.eval(user_input)"

    # When
    ast_tree = parse(code)

    rules = [
        Rule(
            rule_id="python-eval",
            message="Avoid using eval()",
            pattern=Pattern(node="Call", function="eval")
        )
    ]

    engine = RuleEngine(rules=rules, matcher=RuleMatcher())
    engine.visit(ast_tree)

    # Then
    assert engine.findings == []

def test_should_report_finding_for_multiple_rules():
    # Given
    code = """
eval(user_input)
exec(admin_input)
"""

    # When
    ast_tree = parse(code)
    rules = [
        Rule(
            rule_id="python-eval",
            message="Avoid using eval()",
            pattern=Pattern(node="Call", function="eval")
        ),
        Rule(
            rule_id="python-exec",
            message="Avoid using exec()",
            pattern=Pattern(node="Call", function="exec")
        )
    ]

    engine = RuleEngine(rules=rules, matcher=RuleMatcher())
    engine.visit(ast_tree)

    # Then
    assert engine.findings == [
        Finding(
            rule_id="python-eval",
            message="Avoid using eval()",
            line=2,
            column=0
        ),
        Finding(
            rule_id="python-exec",
            message="Avoid using exec()",
            line=3,
            column=0
        )
    ]

def test_should_report_finding_for_import():
    # Given
    code = "import subprocess"

    ast_tree = parse(code)

    rules = [
        Rule(
            rule_id="python-subprocess",
            message="Avoid importing subprocess",
            pattern=Pattern(
                node="Import",
                name="subprocess"
            )
        )
    ]

    matcher = RuleMatcher()
    engine = RuleEngine(
        rules=rules,
        matcher=matcher
    )

    # When
    engine.visit(ast_tree)

    # Then
    assert engine.findings == [
        Finding(
            rule_id="python-subprocess",
            message="Avoid importing subprocess",
            line=1,
            column=0
        )
    ]