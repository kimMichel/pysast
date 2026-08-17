from pysast.models.argument_pattern import ArgumentPattern

def test_should_create_argument_pattern():
    # Given
    pattern = ArgumentPattern(position=0)

    # When / Then
    assert pattern == ArgumentPattern(position=0)

def test_should_create_argument_pattern_with_node():
    # Given
    pattern = ArgumentPattern(
        position=0,
        node="Name"
    )

    # When / Then
    assert pattern == ArgumentPattern(
        position=0,
        node="Name"
    )