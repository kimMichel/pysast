from dataclasses import dataclass
from pysast.models.pattern import Pattern

@dataclass
class Rule:
    rule_id: str
    message: str
    pattern: Pattern