import sys
import os
from src.lexer import Lexer
from src.parser import Parser
from src.semantic_analyzer import SemanticAnalyzer

if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')
if len(sys.argv) < 3:
    print("Usage: python -m src.main --<milestone> <filepath>")
    sys.exit(1)

milestone_arg = sys.argv[1]
milestone = int(milestone_arg.split('-')[-1])
input_path = sys.argv[2]

if not os.path.exists(input_path):
    milestone_name = milestone_arg.replace('--', '')
    potential_path = os.path.join('test', milestone_name, 'input', input_path)
    
    if os.path.exists(potential_path):
        input_path = potential_path
    else:
        print(f"Error: File not found: '{input_path}'")
        sys.exit(1)

base_dir = os.path.dirname(__file__)
dfa_rules_file = os.path.join(base_dir, 'dfa-rules.txt')

if not os.path.exists(dfa_rules_file):
    print(f"Error: DFA rules file not found at: {dfa_rules_file}")
    sys.exit(1)

source_code = ""
try:
    with open(input_path, 'r', encoding='utf-8') as f:
        source_code = f.read()
except Exception as e:
    print(f"Error reading input file: {e}")
    sys.exit(1)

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
    lexer = Lexer(source_code, dfa_rules_file)
    tokens = lexer.tokenize()
except Exception as e:
    print(f"Lexer Error: {e}")
    sys.exit(1)

if milestone == 1:
    for token in tokens:
        print(f"{token.type}({token.value})")
    sys.exit(0)

parser = Parser()
try:
    ast_tree = parser.parse(tokens)
except Exception as e:
    print(f"Syntax Error: {e}")
    sys.exit(1)

if milestone == 2:
    print(ast_tree)
    sys.exit(0)

if milestone == 3:
    analyzer = SemanticAnalyzer()
    try:
        decorated_tree, symbol_table = analyzer.analyze(ast_tree)
        
        print("\nSymbol Table (Tab)")
        print(f"{'Index':<5} {'ID':<15} {'Type':<5} {'Obj':<5} {'Link':<5} {'Level':<5}")
        print("-" * 55)
        for i, entry in enumerate(symbol_table.tab):
            if entry['id']: 
                print(f"{i:<5} {entry['id']:<15} {entry['type']:<5} {entry['obj']:<5} {entry['link']:<5} {entry['lev']:<5}")

        print("\nAST")
        print(decorated_tree)

    except Exception as e:
        print(f"Semantic Error: {e}")
        sys.exit(1)
