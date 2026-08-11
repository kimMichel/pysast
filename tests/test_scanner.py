import textwrap

from pysast.models.finding import Finding
from pysast.scanner import scan

def test_should_scan_files_using_rules(tmp_path):
    # Given
    source_file = tmp_path / "example.py"
    source_file.write_text(
        "eval(user_input)"
    )

    rule_dir = tmp_path / "rules"
    rule_dir.mkdir()

    rule_file = rule_dir / "python-eval.yml"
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
    findings = scan(source_file, rule_dir)

    # Then
    assert findings == [
        Finding(
            rule_id="python-eval",
            message="Avoid using eval()",
            line=1,
            column=0
        )
    ]