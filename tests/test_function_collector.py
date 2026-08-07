from pysast.parser import parse
from pysast.function_collector import FunctionCollector

def test_should_collect_all_function_names():
    # Given
    code = """def foo():
    def inner():
        pass
    return inner()

def bar():
    pass
"""

    # When
    ast_tree = parse(code)

    collector = FunctionCollector()
    collector.visit(ast_tree)

    # Then
    assert collector.function_names == ["foo", "inner", "bar"]

