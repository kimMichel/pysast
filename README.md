# PySAST

A lightweight Static Application Security Testing (SAST) engine written in Python.

PySAST was created as a learning project to understand how SAST tools work internally, from source-code parsing to vulnerability detection and reporting.

> Note: This project is not intended to compete with production-grade SAST solutions. Its primary purpose is educational.

## Overview

SAST tools analyze source code without executing the application, looking for patterns that may indicate security vulnerabilities or insecure coding practices.

PySAST implements a simplified version of this process:

```text
Source Code
     │
     ▼
   Loader
     │
     ▼
   Parser
     │
     ▼
    AST
     │
     ▼
 RuleLoader ──────► YAML Rules
     │
     ▼
 RuleEngine
     │
     ▼
 RuleMatcher
     │
     ▼
  Findings
     │
     ▼
   Report
```

The project intentionally keeps the architecture small so that each component can be understood independently.

## What I Learned

The main objective of this project was not to create a feature-rich security scanner, but to understand what happens under the hood of a SAST tool.

Some of the concepts explored include:

- Python AST
- `ast.NodeVisitor`
- Static code analysis
- Rule-based vulnerability detection
- AST pattern matching
- YAML-based security rules
- Separation of parsing and detection
- Finding/report generation
- CLI design
- Test-Driven Development
- Unit testing with `pytest`
- End-to-end testing
- Designing a small security-analysis DSL

## Architecture

### Loader

Responsible for reading source files.

```python
source = load(source_file)
```

The loader doesn't perform any security analysis. It only handles retrieving the source code.

### Parser

The source code is converted into a Python Abstract Syntax Tree.

```python
tree = ast.parse(source)
```

For example:

```python
eval(user_input)
```

becomes an AST structure roughly equivalent to:

```text
Call
├── func
│   └── Name("eval")
└── args
    └── Name("user_input")
```

This is the fundamental mechanism that allows PySAST to reason about the structure of the code rather than searching for strings.

### RuleLoader

Security rules are defined using YAML.

Example:

```yaml
id: python-eval
message: Avoid using eval()

pattern:
  node: Call
  function: eval
```

RuleLoader converts the YAML representation into Python models:

```text
YAML
 ↓
RuleLoader
 ↓
Rule
 ↓
Pattern
```

This separation allows the analysis engine to remain independent from the rule-definition format.

### Rule and Pattern Models

Rules contain metadata and a pattern describing what should be detected.

For example:

```python
Rule(
    rule_id="python-eval",
    message="Avoid using eval()",
    pattern=Pattern(
        node="Call",
        function="eval"
    )
)
```

Patterns evolved during the project to support increasingly specific AST structures.

Examples:

```yaml
# Function calls
pattern:
  node: Call
  function: eval
```

```yaml
# Module functions
pattern:
  node: Call
  module: subprocess
  function: run
```

```yaml
# Keyword arguments
pattern:
  node: Call
  module: subprocess
  function: run
  keyword:
    name: shell
    value: true
```

```yaml
# Positional arguments
pattern:
  node: Call
  function: eval
  argument:
    position: 0
```

```yaml
# Argument node types
pattern:
  node: Call
  function: eval
  argument:
    position: 0
    node: Name
```

This progressively evolved into a small declarative language for describing AST patterns.

### RuleMatcher

`RuleMatcher` is responsible for determining whether an AST node matches a rule.

For example:

```python
subprocess.run(command, shell=True)
```

can be represented in the AST approximately as:

```text
Call
├── func
│   └── Attribute
│       ├── value
│       │   └── Name("subprocess")
│       └── attr = "run"
│
└── keywords
    └── keyword
        ├── arg = "shell"
        └── value
            └── Constant(True)
```

The matcher compares this structure against the rule's `Pattern`.

This was one of the most important parts of the project because it demonstrates how a SAST engine can move from:

- "search for this string"
- to "does this piece of code have this structural property?"

### RuleEngine

The `RuleEngine` traverses the AST and delegates matching to `RuleMatcher`.

Conceptually:

```text
AST
 │
 ├── Node
 ├── Node
 ├── Call ─────► RuleMatcher
 │                  │
 │                  └── Match?
 │                       │
 │                       ▼
 │                    Finding
 │
 └── Node
```

The engine is responsible for traversing the tree and creating `Finding` objects when a rule matches.

### Findings

A finding represents a detected security issue.

Example:

```python
Finding(
    rule_id="python-eval",
    message="Avoid using eval()",
    line=1,
    column=0
)
```

This separation is useful because detection and reporting are independent concerns.

The engine detects `Finding`, while the CLI decides how to present it.

## Rules Implemented

The project currently demonstrates several types of rules.

### 1. Detect `eval()`

```yaml
id: python-eval
message: Avoid using eval()

pattern:
  node: Call
  function: eval
```

Detects:

```python
eval(user_input)
```

### 2. Detect subprocess imports

```yaml
id: python-subprocess
message: Avoid importing subprocess

pattern:
  node: Import
  name: subprocess
```

Detects:

```python
import subprocess
```

### 3. Detect specific imports from a module

```yaml
id: python-popen
message: Avoid importing Popen from subprocess

pattern:
  node: ImportFrom
  module: subprocess
  name: Popen
```

Detects:

```python
from subprocess import Popen
```

### 4. Detect `shell=True`

```yaml
id: python-subprocess-shell
message: Avoid subprocess.run with shell=True

pattern:
  node: Call
  module: subprocess
  function: run
  keyword:
    name: shell
    value: true
```

Detects:

```python
subprocess.run(command, shell=True)
```

but not:

```python
subprocess.run(command, shell=False)
```

### 5. Detect variable passed to `eval`

```yaml
id: python-eval-variable
message: Avoid using eval with a variable

pattern:
  node: Call
  function: eval
  argument:
    position: 0
    node: Name
```

This demonstrates how the rule can inspect not only the function being called, but also the structure of its arguments.

### Example output

Given:

```python
import subprocess
from subprocess import Popen

user_input = input()

eval(user_input)
subprocess.run(user_input, shell=True)
```

PySAST can produce findings such as:

```text
python-subprocess: Avoid importing subprocess at line 1, column 0
python-popen: Avoid importing Popen from subprocess at line 3, column 0
python-eval: Avoid using eval() at line 7, column 0
python-subprocess-shell: Avoid subprocess.run with shell=True at line 9, column 0
```

## Running the Project

### 1. Create the virtual environment

```bash
python3 -m venv .venv
```

### 2. Activate it

#### Linux/macOS

```bash
source .venv/bin/activate
```

#### Windows

```powershell
.venv\Scripts\activate
```

### 3. Install the project

```bash
pip install -e .
```

### 4. Run the tests

```bash
pytest
```

### 5. Run PySAST

```bash
pysast examples/vulnerable.py --rules rules
```

## Project Structure

The project follows a relatively simple structure:

```text
pysast/
├── examples/
│   └── vulnerable.py
├── rules/
│   ├── python-eval.yml
│   ├── python-subprocess.yml
│   ├── python-popen.yml
│   └── python-subprocess-shell.yml
├── src/
│   └── pysast/
│       ├── cli.py
│       ├── loader.py
│       ├── parser.py
│       ├── scanner.py
│       ├── rule_loader.py
│       ├── rule_engine.py
│       ├── rule_matcher.py
│       └── models/
│           ├── rule.py
│           ├── finding.py
│           ├── pattern.py
│           ├── keyword_pattern.py
│           └── argument_pattern.py
├── tests/
│   ├── test_loader.py
│   ├── test_parser.py
│   ├── test_rule_loader.py
│   ├── test_rule_matcher.py
│   ├── test_rule_engine.py
│   ├── test_scanner.py
│   └── test_cli.py
├── pyproject.toml
└── README.md
```

## Testing Strategy

The project was developed using Test-Driven Development (TDD).

The development process generally followed:

1. Write failing test
2. Implement minimum behavior
3. Run tests
4. Refactor
5. Run complete test suite

### Test levels

- Unit tests
  - Loader
  - Parser
  - RuleLoader
  - RuleMatcher
  - RuleEngine
- Integration tests
  - Scanner
  - Loader
  - Parser
  - RuleLoader
  - RuleEngine
  - RuleMatcher
- End-to-end tests
  - CLI behavior from YAML rules to findings

This helped ensure that the architecture wasn't merely passing isolated unit tests while failing as a complete application.

## What This Project Does Not Implement

PySAST intentionally stops before becoming a production SAST engine.

It does not currently implement:

- Data-flow analysis
- Taint tracking
- Control-flow graphs
- Interprocedural analysis
- Call graph construction
- Type inference
- Symbol resolution
- Cross-file analysis
- Sanitizer detection
- Source-to-sink tracking
- Framework-specific analysis
- SARIF output
- Parallel scanning
- Incremental scanning
- False-positive suppression
- Production-grade rule management

## What a Production SAST Would Add

The most significant next step would be data-flow analysis.

For example:

```python
user_input = request.args["name"]
result = eval(user_input)
```

A simple AST pattern matcher can recognize:

```python
eval(...)
```

But it cannot determine that:

```text
request.args["name"]
        ↓
   user_input
        ↓
      eval()
```

represents potentially attacker-controlled data flowing into a dangerous sink.

That requires concepts such as:

- Source
- Data flow
- Propagation
- Sanitizer
- Sink

This is where a SAST engine becomes substantially more sophisticated.

## Project Goal

The goal of PySAST was not to build the next Semgrep, CodeQL, or commercial SAST platform.

The goal was to answer a more fundamental question:

> What actually happens inside a SAST tool?

By implementing the pipeline from source code → AST → rules → matching → findings → CLI, the project provides a simplified but concrete mental model of how static security analysis works.

## Future Possibilities

If development continues in the future, possible directions include:

- Data-flow analysis
- Taint tracking
- Control-flow analysis
- Cross-function analysis
- Multiple source languages
- More expressive rule patterns
- SARIF reporting
- IDE integration
- CI/CD integration
- Performance optimization

For now, however, the project has achieved its primary educational objective.

## License

This project is licensed under the [MIT License](LICENSE).

```text
MIT License

Copyright (c) 2026 PySAST

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
