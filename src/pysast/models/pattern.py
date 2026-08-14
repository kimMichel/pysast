from dataclasses import dataclass

@dataclass
class Pattern:
    node: str
    function: str | None = None
    name: str | None = None
    module: str | None = None