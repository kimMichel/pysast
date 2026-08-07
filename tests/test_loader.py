from pysast.loader import load

def test_should_load_existing_file(tmp_path):
    # Given
    file_path = tmp_path / "example.py"
    file_path.write_text("print('Hello, world!')")

    # When
    content = load(file_path)

    # Then
    assert content == "print('Hello, world!')"
