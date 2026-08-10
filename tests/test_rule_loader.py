import textwrap

from pysast.models.rule import Rule
from pysast.rule_loader import RuleLoader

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
            node="Call",
            function="eval"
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
        node="Call",
        function="eval"
    ) in rules

    assert Rule(
        rule_id="python-exec",
        message="Avoid using exec()",
        node="Call",
        function="exec"
    ) in rules