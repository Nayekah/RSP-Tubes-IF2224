import sys
import os
from src.lexer import Lexer
from src.parser import Parser

if len(sys.argv) != 3 or not sys.argv[1].startswith('--'):
    print("Usage:")
    print("  uv run -m src.main --<milestone> <filename.pas>")
    print("\nExample:")
    print("  uv run -m src.main --milestone-1 1.pas")
    sys.exit(1)

milestone = sys.argv[1][2:]
filename = sys.argv[2]

# exttension check
if not filename.lower().endswith(".pas"):
    print(f"Error: Wrong extension for file '{filename}'. Expected .pas")
    sys.exit(1)

base_dir = os.path.join('test', milestone, 'input')

# base directory
if not os.path.exists(base_dir):
    print(f"Error: Base directory not found: '{base_dir}'")
    sys.exit(1)
if not os.path.isdir(base_dir):
    print(f"Error: Base path is not a directory: '{base_dir}'")
    sys.exit(1)

input_file = os.path.join(base_dir, filename)

# file validation
if not os.path.exists(input_file):
    print(f"Error: File not found: '{input_file}'")
    sys.exit(1)
if not os.path.isfile(input_file):
    print(f"Error: Path is not a file: '{input_file}'")
    sys.exit(1)

# load dfa rules
dfa_rules_file = os.path.join(os.path.dirname(__file__), 'dfa-rules.txt')
if not os.path.exists(dfa_rules_file):
    print(f"Error: DFA rules file not found: '{dfa_rules_file}'")
    sys.exit(1)
if not os.path.isfile(dfa_rules_file):
    print(f"Error: DFA rules path is not a file: '{dfa_rules_file}'")
    sys.exit(1)

try:
    with open(input_file, 'r', encoding='utf-8') as f:
        source_code = f.read()
except PermissionError:
    print(f"Error: Permission denied opening file '{input_file}'")
    sys.exit(1)
except Exception as e:
    print(f"Error: Failed to read '{input_file}': {e}")
    sys.exit(1)

# initialize lexer
lexer = Lexer(source_code, dfa_rules_file)
tokens = lexer.tokenize()

# print tokens
"""
for token in tokens:
    print(token)
"""

# initialize parser
parser = Parser()
tree = parser.parse(tokens)

# print parse tree
print(tree)