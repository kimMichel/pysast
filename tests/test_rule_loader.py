import textwrap
import pytest

from pysast.models.rule import Rule
from pysast.rule_loader import RuleLoader
from pysast.models.pattern import Pattern
from pysast.models.keyword_pattern import KeywordPattern
from pysast.models.argument_pattern import ArgumentPattern

def test_should_load_all_rules_from_directory(tmp_path):
    # Given
    rules_dir = tmp_path / "rules"
    rules_dir.mkdir()

    rule_file = rules_dir / "python-eval.yml"
    rule_file.write_text(
        textwrap.dedent(
            """
            id: python-eval

            message: Avoid using eval()

            pattern:
              node: Call
              function: eval
            """
        ).strip()
    )
    
    # When
    loader = RuleLoader()
    rules = loader.load_rules(rules_dir)

    # Then
    assert rules == [
        Rule(
            rule_id="python-eval",
            message="Avoid using eval()",
            pattern=Pattern(
                node="Call",
                function="eval"
            )
        )
    ]

def test_should_load_all_rules_from_directory_with_multiple_rule_files(tmp_path):
    # Given
    rules_dir = tmp_path / "rules"
    rules_dir.mkdir()

    rule_file1 = rules_dir / "python-eval.yml"
    rule_file1.write_text(
        textwrap.dedent(
            """
            id: python-eval

            message: Avoid using eval()

            pattern:
              node: Call
              function: eval
            """
        ).strip()
    )

    rule_file2 = rules_dir / "python-exec.yml"
    rule_file2.write_text(
        textwrap.dedent(
            """
            id: python-exec

            message: Avoid using exec()

            pattern:
              node: Call
              function: exec
            """
        ).strip()
    )

    # When
    loader = RuleLoader()
    rules = loader.load_rules(rules_dir)

    # Then
    assert len(rules) == 2

    assert Rule(
        rule_id="python-eval",
        message="Avoid using eval()",
        pattern=Pattern(
            node="Call",
            function="eval"
        )
    ) in rules

    assert Rule(
        rule_id="python-exec",
        message="Avoid using exec()",
        pattern=Pattern(
            node="Call",
            function="exec"
        )
    ) in rules

def test_should_raise_exception_when_rule_directory_does_not_exist(tmp_path):
    # Given
    rules_dir = tmp_path / "does-not-exist"

    # When / Then
    with pytest.raises(FileNotFoundError):
        RuleLoader().load_rules(rules_dir)

def test_should_load_rule_with_import_pattern(tmp_path):
    # Given
    rules_dir = tmp_path / "rules"
    rules_dir.mkdir()

    rule_file = rules_dir / "python-subprocess.yml"
    rule_file.write_text(
        textwrap.dedent(
            """
            id: python-subprocess

            message: Avoid importing subprocess

            pattern:
              node: Import
              name: subprocess
            """
        ).strip()
    )

    # When
    loader = RuleLoader()
    rules = loader.load_rules(rules_dir)

    # Then
    assert rules == [
        Rule(
            rule_id="python-subprocess",
            message="Avoid importing subprocess",
            pattern=Pattern(
                node="Import",
                name="subprocess"
            )
        )
    ]

def test_should_load_rule_with_import_from_pattern(tmp_path):
    # Given
    rules_dir = tmp_path / "rules"
    rules_dir.mkdir()

    rule_file = rules_dir / "python-popen.yml"
    rule_file.write_text(
        textwrap.dedent(
            """
            id: python-popen

            message: Avoid importing Popen from subprocess

            pattern:
              node: ImportFrom
              module: subprocess
              name: Popen
            """
        ).strip()
    )

    # When
    loader = RuleLoader()
    rules = loader.load_rules(rules_dir)

    # Then
    assert rules == [
        Rule(
            rule_id="python-popen",
            message="Avoid importing Popen from subprocess",
            pattern=Pattern(
                node="ImportFrom",
                module="subprocess",
                name="Popen"
            )
        )
    ]

def test_should_load_rule_with_keyword_pattern(tmp_path):
    # Given
    rules_dir = tmp_path / "rules"
    rules_dir.mkdir()

    rule_file = rules_dir / "python-subprocess-shell.yml"
    rule_file.write_text(
        textwrap.dedent(
            """
            id: python-subprocess-shell

            message: Avoid subprocess.run with shell=True

            pattern:
              node: Call
              module: subprocess
              function: run
              keyword:
                name: shell
                value: true
            """
        ).strip()
    )

    # When
    loader = RuleLoader()
    rules = loader.load_rules(rules_dir)

    # Then
    assert rules == [
        Rule(
            rule_id="python-subprocess-shell",
            message="Avoid subprocess.run with shell=True",
            pattern=Pattern(
                node="Call",
                module="subprocess",
                function="run",
                keyword=KeywordPattern(
                    name="shell",
                    value=True
                )
            )
        )
    ]

def test_should_load_rule_with_argument_pattern(tmp_path):
    # Given
    rules_dir = tmp_path / "rules"
    rules_dir.mkdir()

    rule_file = rules_dir / "python-eval-variable.yml"
    rule_file.write_text(
        textwrap.dedent(
            """
            id: python-eval-variable

            message: Avoid using eval with a variable

            pattern:
              node: Call
              function: eval
              argument:
                position: 0
                node: Name
            """
        ).strip()
    )

    # When
    loader = RuleLoader()
    rules = loader.load_rules(rules_dir)

    # Then
    assert rules == [
        Rule(
            rule_id="python-eval-variable",
            message="Avoid using eval with a variable",
            pattern=Pattern(
                node="Call",
                function="eval",
                argument=ArgumentPattern(
                    position=0,
                    node="Name"
                )
            )
        )
    ]