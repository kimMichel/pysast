from pysast.loader import load
from pysast.parser import parse
from pysast.rule_loader import RuleLoader
from pysast.rule_engine import RuleEngine
from pysast.rule_matcher import RuleMatcher

def scan(source_file, rules_dir):
    source_content = load(source_file)
    ast_tree = parse(source_content)

    loader = RuleLoader()
    matcher = RuleMatcher()
    rules = loader.load_rules(rules_dir)

    engine = RuleEngine(rules=rules, matcher=matcher)
    engine.visit(ast_tree)

    return engine.findings