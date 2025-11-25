import sys
import os
from src.lexer import Lexer
from src.parser import Parser

try:
    from src.semantic_analyzer import SemanticAnalyzer
except ImportError:
    SemanticAnalyzer = None

def main():
    if sys.stdout.encoding != 'utf-8':
        sys.stdout.reconfigure(encoding='utf-8')
    if len(sys.argv) < 3:
        print("Usage: python -m src.main --<milestone> <filepath>")
        sys.exit(1)

    milestone_arg = sys.argv[1]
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

    try:
        lexer = Lexer(source_code, dfa_rules_file)
        tokens = lexer.tokenize()
    except Exception as e:
        print(f"Lexer Error: {e}")
        sys.exit(1)

    parser = Parser()
    try:
        ast_tree = parser.parse(tokens)
    except Exception as e:
        print(f"Syntax Error: {e}")
        sys.exit(1)

    if milestone_arg == '--milestone-3':
        if SemanticAnalyzer is None:
            print("Error: Module src.semantic_analyzer not found.")
            sys.exit(1)
            
        print("\nSemantic Analysis")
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

    else:
        print(ast_tree)

if __name__ == "__main__":
    main()