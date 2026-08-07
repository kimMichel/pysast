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