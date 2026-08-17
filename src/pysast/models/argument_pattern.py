from dataclasses import dataclass

@dataclass
class ArgumentPattern:
    position: int
    node: str | None = None