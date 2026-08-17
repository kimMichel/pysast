from dataclasses import dataclass
from pysast.models.keyword_pattern import KeywordPattern
from pysast.models.argument_pattern import ArgumentPattern

@dataclass
class Pattern:
    node: str
    function: str | None = None
    name: str | None = None
    module: str | None = None
    keyword: KeywordPattern | None = None
    argument: ArgumentPattern | None = None