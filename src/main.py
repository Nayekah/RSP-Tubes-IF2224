import sys
import os
from lexer import Lexer


def find_file(filepath: str) -> str:
    if os.path.exists(filepath):
        return filepath

    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)

    candidate_paths = [
        filepath,
        os.path.join(os.getcwd(), filepath),
        os.path.join(parent_dir, filepath),
        os.path.join(script_dir, filepath)
    ]

    for path in candidate_paths:
        if os.path.exists(path):
            return path

    return None


def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python main.py --<milestone> <filename>")
        print("\nExamples:")
        print("  python main.py --milestone-1 test1.pas")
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
    else:  # No milestone flag
        input_file = sys.argv[1]
    
    # check .pas extension
    if not input_file.lower().endswith('.pas'):
        print(f"Error: Input file must have .pas extension")
        sys.exit(1)

    # Load DFA rules
    dfa_rules_file = os.path.join(os.path.dirname(__file__), 'dfa-rules.txt')

    if not os.path.exists(dfa_rules_file):
        print(f"Error: DFA rules file '{dfa_rules_file}' not found")
        sys.exit(1)

    resolved_input = find_file(input_file)
    if not resolved_input:
        print(f"Error: File '{input_file}' not found")
        sys.exit(1)

    try:
        with open(resolved_input, 'r') as f:
            source_code = f.read()
    except Exception as e:
        print(f"Error reading file: {e}")
        sys.exit(1)

    # Initialize lexer
    lexer = Lexer(source_code, dfa_rules_file)
    tokens = lexer.tokenize()

    # Print tokens
    for token in tokens:
        print(token)


if __name__ == "__main__":
    main()
