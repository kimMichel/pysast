from dataclasses import dataclass
from pysast.models.keyword_pattern import KeywordPattern

@dataclass
class Pattern:
    node: str
    function: str | None = None
    name: str | None = None
    module: str | None = None
    keyword: KeywordPattern | None = None