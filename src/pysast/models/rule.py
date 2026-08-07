from dataclasses import dataclass

@dataclass
class Rule:
    rule_id: str
    message: str
    node: str
    function: str