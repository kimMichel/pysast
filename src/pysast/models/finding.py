from dataclasses import dataclass

@dataclass
class Finding:
    rule_id: str
    message: str
    line: int
    column: int