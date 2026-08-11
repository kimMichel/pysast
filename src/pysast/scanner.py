from pysast.loader import load
from pysast.parser import parse
from pysast.rule_loader import RuleLoader
from pysast.rule_engine import RuleEngine

def scan(source_file, rules_dir):
    source_content = load(source_file)
    ast_tree = parse(source_content)

    loader = RuleLoader()
    rules = loader.load_rules(rules_dir)

    engine = RuleEngine(rules=rules)
    engine.visit(ast_tree)

    return engine.findings