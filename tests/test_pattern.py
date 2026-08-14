from pysast.models.pattern import Pattern

def test_should_create_pattern():
    # Given
    pattern = Pattern(node="Call", function="eval")

    # When/Then
    assert pattern == Pattern(node="Call", function="eval")