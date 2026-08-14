import yaml
from pathlib import Path
from pysast.models.rule import Rule
from pysast.models.pattern import Pattern

class RuleLoader:
    def load_rules(self, rules_dir: Path) -> list[Rule]:
        rules = []

        if not rules_dir.exists() or not rules_dir.is_dir():
            raise FileNotFoundError(2, "No such file or directory", str(rules_dir))
        for rule_file in rules_dir.glob("*.yml"):
            with open(rule_file, "r", encoding="utf-8") as f:
                rule_data = yaml.safe_load(f)
                rule = Rule(
                    rule_id=rule_data["id"],
                    message=rule_data["message"],
                    pattern=Pattern(
                        node=rule_data["pattern"]["node"],
                        function=rule_data["pattern"]["function"]
                    )
                )
                rules.append(rule)
        return rules