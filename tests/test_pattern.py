from pysast.models.pattern import Pattern

def test_should_create_pattern():
    # Given
    pattern = Pattern(node="Call", function="eval")

    # When/Then
    assert pattern == Pattern(node="Call", function="eval")

def test_should_create_pattern_of_import():
    # Given
    pattern = Pattern(node="Import", name="subprocess")

    # When/Then
    assert pattern == Pattern(node="Import", name="subprocess")