from pysast.loader import load

def test_should_load_existing_file(tmp_path):
    # Given
    file_path = tmp_path / "example.py"
    file_path.write_text("print('Hello, world!')")

    # When
    content = load(file_path)

    # Then
    assert content == "print('Hello, world!')"

def test_should_raise_file_not_found_error_for_non_existing_file():
    # Given
    file_path = "non_existing_file.py"

    # When / Then
    try:
        load(file_path)
    except FileNotFoundError:
        pass
    else:
        assert False, "Expected FileNotFoundError"