from pysast.models.pattern import Pattern
from pysast.models.rule import Rule

def test_should_create_rule_with_pattern():
    # Given
    pattern = Pattern(node="Call", function="eval")

    # When
    rule = Rule(
        rule_id="python-eval",
        message="Avoid using eval()",
        pattern=pattern
    )

    # Then
    assert rule == Rule(
        rule_id="python-eval",
        message="Avoid using eval()",
        pattern=Pattern(
            node="Call",
            function="eval"
        )
    )