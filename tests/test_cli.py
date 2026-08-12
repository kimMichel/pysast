import pytest

from pathlib import Path
from pysast.models.finding import Finding
from pysast.cli import main
from pysast.cli import report_findings


def test_should_print_findings(capsys):
    # Given
    findings = [
        Finding(
            rule_id="python-eval",
            message="Avoid using eval()",
            line=1,
            column=0
        )
    ]

    report_findings(findings)

    captured = capsys.readouterr()

    assert captured.out == "python-eval: Avoid using eval() at line 1, column 0\n"

def test_should_print_multiple_findings(capsys):
    # Given
    findings = [
        Finding(
            rule_id="python-eval",
            message="Avoid using eval()",
            line=1,
            column=0
        ),
        Finding(
            rule_id="python-exec",
            message="Avoid using exec()",
            line=2,
            column=4
        )
    ]

    report_findings(findings)

    captured = capsys.readouterr()

    assert captured.out == (
        "python-eval: Avoid using eval() at line 1, column 0\n"
        "python-exec: Avoid using exec() at line 2, column 4\n"
    )

def test_should_scan_file_and_print_findings(monkeypatch, capsys):
    # Given
    findings = [
        Finding(
            rule_id="python-eval",
            message="Avoid using eval()",
            line=1,
            column=0
        )
    ]

    def fake_scan(source_file, rules_dir):
        assert source_file == Path("example.py")
        assert rules_dir == Path("rules")
        return findings

    monkeypatch.setattr("pysast.cli.scan", fake_scan)

    # When
    main(["example.py", "--rules", "rules"])

    # Then
    captured = capsys.readouterr()

    assert captured.out == (
        "python-eval: Avoid using eval() at line 1, column 0\n"
    )


def test_should_fail_when_no_arguments_are_provided(capsys):
    # When / Then
    with pytest.raises(SystemExit) as exc_info:
        main([])

    captured = capsys.readouterr()

    assert exc_info.value.code == 2
    assert "usage:" in captured.err


def test_should_fail_when_rules_argument_is_missing(capsys):
    # When / Then
    with pytest.raises(SystemExit) as exc_info:
        main(["example.py"])

    captured = capsys.readouterr()

    assert exc_info.value.code == 2
    assert "--rules" in captured.err

def test_should_fail_when_source_file_does_not_exist(capsys):
    # Given
    source_file = "does-not-exist.py"
    rules_dir = "rules"

    # When / Then
    with pytest.raises(SystemExit) as exc_info:
        main([source_file, "--rules", rules_dir])

    captured = capsys.readouterr()

    assert exc_info.value.code == 1
    assert "does-not-exist.py" in captured.err
    assert "not found" in captured.err

def test_should_fail_when_rules_directory_does_not_exist(tmp_path, capsys):
    # Given
    source_file = tmp_path / "example.py"
    source_file.write_text("print('Hello, world!')")

    rules_dir = tmp_path / "does-not-exist"

    # When / Then
    with pytest.raises(SystemExit) as exc_info:
        main([str(source_file), "--rules", str(rules_dir)])

    captured = capsys.readouterr()

    assert exc_info.value.code == 1
    assert str(rules_dir) in captured.err
    assert "not found" in captured.err