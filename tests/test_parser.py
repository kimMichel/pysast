import ast
from pysast.parser import parse

def test_should_parse_string_into_ast_module():
    # Given
    code = "print('Hello, world!')"

    # When
    ast_tree = parse(code)

    # Then
    assert isinstance(ast_tree, ast.Module)
