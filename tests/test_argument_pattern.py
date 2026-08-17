from pysast.models.argument_pattern import ArgumentPattern

def test_should_create_argument_pattern():
    # Given
    pattern = ArgumentPattern(position=0)

    # When / Then
    assert pattern == ArgumentPattern(position=0)