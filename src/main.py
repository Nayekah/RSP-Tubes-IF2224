import sys
import os
from src.lexer import Lexer
from src.parser import Parser
from src.semantic_analyzer import SemanticAnalyzer

if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

if len(sys.argv) != 3 or not sys.argv[1].startswith('--milestone-'):
    print("Usage: python -m src.main --milestone-<number> <filename.pas>")
    print("Example: uv run -m src.main --milestone-1 1.pas")
    sys.exit(1)

milestone_arg = sys.argv[1]
milestone_num = int(milestone_arg.split('-')[-1])
filename = sys.argv[2]

# file validation
if not filename.lower().endswith('.pas'):
    print(f"Error: Wrong extension for file '{filename}'. Expected .pas")
    sys.exit(1)

milestone_dir = f'milestone-{milestone_num}'
input_dir = os.path.join('test', milestone_dir, 'input')

if not os.path.exists(input_dir):
    print(f"Error: Input directory not found: '{input_dir}'")
    sys.exit(1)

input_file = os.path.join(input_dir, filename)

if not os.path.exists(input_file):
    print(f"Error: File not found: '{input_file}'")
    sys.exit(1)

dfa_rules_file = os.path.join(os.path.dirname(__file__), 'dfa-rules.txt')

if not os.path.exists(dfa_rules_file):
    print(f"Error: DFA rules file not found: '{dfa_rules_file}'")
    sys.exit(1)

try:
    with open(input_file, 'r', encoding='utf-8') as f:
        source_code = f.read()
except Exception as e:
    print(f"Error reading input file: {e}")
    sys.exit(1)

try:
    lexer = Lexer(source_code, dfa_rules_file)
    tokens = lexer.tokenize()
except Exception as e:
    print(f"Lexer Error: {e}")
    sys.exit(1)

# lexical analysis output
if milestone_num == 1:
    for token in tokens:
        print(f"{token.type}({token.value})")
    sys.exit(0)

parser = Parser()
try:
    ast_tree = parser.parse(tokens)
except Exception as e:
    print(f"Syntax Error: {e}")
    sys.exit(1)

# syntax analysis output
if milestone_num == 2:
    print(ast_tree)
    sys.exit(0)

# semantic analysis output
if milestone_num == 3:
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
