from pysast.models.pattern import Pattern
from pysast.models.keyword_pattern import KeywordPattern
from pysast.models.argument_pattern import ArgumentPattern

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

def test_should_create_pattern_of_import_from():
    # Given
    pattern = Pattern(node="ImportFrom", module="subprocess", name="Popen")

    # When/Then
    assert pattern == Pattern(node="ImportFrom", module="subprocess", name="Popen")

def test_should_create_pattern_of_module_function_call():
    # Given
    pattern = Pattern(
        node="Call",
        module="subprocess",
        function="run"
    )

    # When / Then
    assert pattern == Pattern(
        node="Call",
        module="subprocess",
        function="run"
    )

def test_should_create_pattern_with_keyword():
    # Given
    pattern = Pattern(
        node="Call",
        module="subprocess",
        function="run",
        keyword=KeywordPattern(
            name="shell",
            value=True
        )
    )

    # When / Then
    assert pattern == Pattern(
        node="Call",
        module="subprocess",
        function="run",
        keyword=KeywordPattern(
            name="shell",
            value=True
        )
    )

def test_should_create_pattern_with_argument():
    # Given
    pattern = Pattern(
        node="Call",
        module="subprocess",
        function="run",
        argument=ArgumentPattern(
            position=0
        )
    )

    # When / Then
    assert pattern == Pattern(
        node="Call",
        module="subprocess",
        function="run",
        argument=ArgumentPattern(
            position=0
        )
    )

def test_should_create_pattern_with_argument_node():
    # Given
    pattern = Pattern(
        node="Call",
        function="eval",
        argument=ArgumentPattern(
            position=0,
            node="Name"
        )
    )

    # When / Then
    assert pattern == Pattern(
        node="Call",
        function="eval",
        argument=ArgumentPattern(
            position=0,
            node="Name"
        )
    )