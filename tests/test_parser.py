import ast
import pytest
from pysast.parser import parse

def test_should_parse_string_into_ast_module():
    # Given
    code = "print('Hello, world!')"

    # When
    ast_tree = parse(code)

    # Then
    assert isinstance(ast_tree, ast.Module)

def test_should_raise_syntax_error_for_invalid_python_code():
    # Given
    invalid_code = "print('Hello, world!'"

    # When / Then
    with pytest.raises(SyntaxError):
        parse(invalid_code)

def test_should_parse_empty_string_into_ast_module():
    # Given
    empty_code = ""

    # When
    ast_tree = parse(empty_code)

    # Then
    assert isinstance(ast_tree, ast.Module)