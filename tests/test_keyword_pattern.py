from pysast.models.keyword_pattern import KeywordPattern

def test_should_create_keyword_pattern():
    # Given
    pattern = KeywordPattern(
        name="shell",
        value=True
    )

    # When / Then
    assert pattern == KeywordPattern(
        name="shell",
        value=True
    )