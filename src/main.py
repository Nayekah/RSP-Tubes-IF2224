import sys
import os
from src.lexer import Lexer

if len(sys.argv) < 2:
    print("Usage:")
    print("  uv run -m src.main --<milestone> <filename.pas>")
    print("\nExamples:")
    print("  uv run -m src.main --milestone-1 1.pas")
    sys.exit(1)

milestone_folder = None
input_file = None

if sys.argv[1].startswith('--'):
    if len(sys.argv) < 3:
        print("Error: Missing filename after milestone flag")
        sys.exit(1)
    milestone_folder = sys.argv[1][2:]
    filename = sys.argv[2]
    input_file = os.path.join('test', milestone_folder, filename)
else:  # no milestone flag
    input_file = sys.argv[1]

# check .pas extension
if not input_file.lower().endswith('.pas'):
    print(f"Error: Input file must have .pas extension")
    sys.exit(1)

# load DFA rules
dfa_rules_file = os.path.join(os.path.dirname(__file__), 'dfa-rules.txt')

if not os.path.exists(dfa_rules_file):
    print(f"Error: DFA rules file '{dfa_rules_file}' not found")
    sys.exit(1)

try:
    with open(input_file, 'r') as f:
        source_code = f.read()
except Exception as e:
    print(f"Error reading file: {e}")
    sys.exit(1)

# initialize lexer
lexer = Lexer(source_code, dfa_rules_file)
tokens = lexer.tokenize()

# print tokens
for token in tokens:
    print(token)