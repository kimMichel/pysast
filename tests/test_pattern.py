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