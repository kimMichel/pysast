import yaml
from pathlib import Path
from pysast.models.rule import Rule
from pysast.models.pattern import Pattern
from pysast.models.keyword_pattern import KeywordPattern
from pysast.models.argument_pattern import ArgumentPattern

class RuleLoader:
    def load_rules(self, rules_dir: Path) -> list[Rule]:
        rules = []

        if not rules_dir.exists() or not rules_dir.is_dir():
            raise FileNotFoundError(
                2,
                "No such file or directory",
                rules_dir
            )

        for rule_file in rules_dir.glob("*.yml"):
            with open(rule_file, "r", encoding="utf-8") as f:
                rule_data = yaml.safe_load(f)

                pattern_data = rule_data["pattern"]

                keyword_data = pattern_data.get("keyword")

                keyword = None

                if keyword_data is not None:
                    keyword = KeywordPattern(
                        name=keyword_data["name"],
                        value=keyword_data["value"]
                    )

                argument_data = pattern_data.get("argument")

                argument = None

                if argument_data is not None:
                    argument = ArgumentPattern(
                        position=argument_data["position"],
                        node=argument_data.get("node")
                    )

                pattern = Pattern(
                    node=pattern_data["node"],
                    function=pattern_data.get("function"),
                    name=pattern_data.get("name"),
                    module=pattern_data.get("module"),
                    keyword=keyword,
                    argument=argument
                )

                rule = Rule(
                    rule_id=rule_data["id"],
                    message=rule_data["message"],
                    pattern=pattern
                )

                rules.append(rule)

        return rules