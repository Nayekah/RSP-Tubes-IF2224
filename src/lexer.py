from typing import List, Optional
from token import Token
from dfa import DFA


class Lexer:
    KEYWORDS = {
        'program', 'var', 'begin', 'end', 'if', 'then', 'else', 'while', 'do',
        'for', 'to', 'downto', 'integer', 'real', 'boolean', 'char', 'array',
        'of', 'procedure', 'function', 'const', 'type', 'div', 'mod', 'and',
        'or', 'not'
    }

    def __init__(self, source_code: str, dfa_rules_file: str):
        self.source = source_code
        self.position = 0
        self.line = 1
        self.column = 1
        self.tokens: List[Token] = []
        self.dfa = DFA(dfa_rules_file)

    def _current_char(self) -> str:
        if self.position < len(self.source):
            return self.source[self.position]
        return ''

    def _peek_char(self, offset: int = 1) -> str:
        pos = self.position + offset
        if pos < len(self.source):
            return self.source[pos]
        return ''

    def _advance(self) -> None:
        if self.position < len(self.source):
            if self.source[self.position] == '\n':
                self.line += 1
                self.column = 1
            else:
                self.column += 1
            self.position += 1

    def _skip_whitespace(self) -> None:
        while self._current_char() in ' \t\n\r':
            self._advance()

    def _skip_comment(self) -> bool:
        if self._current_char() == '{':
            self._advance()
            while self._current_char() and self._current_char() != '}':
                self._advance()
            if self._current_char() == '}':
                self._advance()
            return True
        elif self._current_char() == '(' and self._peek_char() == '*':
            self._advance()
            self._advance()
            while self._current_char():
                if self._current_char() == '*' and self._peek_char() == ')':
                    self._advance()
                    self._advance()
                    break
                self._advance()
            return True
        return False

    def _classify_token_type(self, state: str, lexeme: str) -> str:
        if 'ID' in state:
            lexeme_lower = lexeme.lower()
            if lexeme_lower in self.KEYWORDS:
                if lexeme_lower in ['div', 'mod']:
                    return 'ARITHMETIC_OPERATOR'
                elif lexeme_lower in ['and', 'or', 'not']:
                    return 'LOGICAL_OPERATOR'
                else:
                    return 'KEYWORD'
            return 'IDENTIFIER'
        elif 'NUM' in state or 'REAL' in state:
            return 'NUMBER'
        elif 'STR' in state:
            return 'STRING_LITERAL'
        elif 'CHAR' in state:
            return 'CHAR_LITERAL'
        elif 'SEMI' in state:
            return 'SEMICOLON'
        elif 'COMMA' in state:
            return 'COMMA'
        elif 'COLON' in state:
            return 'COLON'
        elif 'DOT' in state:
            return 'DOT'
        elif 'LPAREN' in state:
            return 'LPARENTHESIS'
        elif 'RPAREN' in state:
            return 'RPARENTHESIS'
        elif 'LBRACK' in state:
            return 'LBRACKET'
        elif 'RBRACK' in state:
            return 'RBRACKET'
        elif 'ASSIGN' in state:
            return 'ASSIGN_OPERATOR'
        elif 'RANGE' in state:
            return 'RANGE_OPERATOR'
        elif state in [
                'State_PLUS', 'State_MINUS', 'State_STAR', 'State_SLASH'
        ]:
            return 'ARITHMETIC_OPERATOR'
        elif state in [
                'State_EQ', 'State_NEQ', 'State_LT', 'State_LE', 'State_GT',
                'State_GE'
        ]:
            return 'RELATIONAL_OPERATOR'
        return 'UNKNOWN'

    def _scan_string(self) -> Optional[Token]:
        start_line = self.line
        start_col = self.column
        lexeme = ''
        self._advance()

        while self._current_char() and self._current_char() != "'":
            lexeme += self._current_char()
            self._advance()

        if self._current_char() == "'":
            self._advance()
            if len(lexeme) == 1:
                return Token('CHAR_LITERAL', f"'{lexeme}'", start_line,
                             start_col)
            return Token('STRING_LITERAL', f"'{lexeme}'", start_line,
                         start_col)
        return None

    def _scan_token(self) -> Optional[Token]:
        start_line = self.line
        start_col = self.column
        start_pos = self.position

        if self._current_char() == "'":
            return self._scan_string()

        current_state = self.dfa.start_state
        lexeme = ''
        last_final_state = None
        last_final_pos = -1

        while self._current_char():
            char = self._current_char()

            success, next_state = self.dfa.get_next_state(current_state, char)

            if not success:
                break

            lexeme += char
            self._advance()
            current_state = next_state

            if self.dfa.is_final_state(current_state):
                last_final_state = current_state
                last_final_pos = self.position

        if last_final_state:
            while self.position > last_final_pos:
                self.position -= 1
                self.column -= 1

            lexeme = self.source[start_pos:last_final_pos]
            token_type = self._classify_token_type(last_final_state, lexeme)

            if token_type == 'KEYWORD':
                lexeme = lexeme.lower()
            elif token_type in ['ARITHMETIC_OPERATOR', 'LOGICAL_OPERATOR']:
                lexeme = lexeme.lower()

            return Token(token_type, lexeme, start_line, start_col)

        self.position = start_pos
        self.column = start_col
        return None

    def tokenize(self) -> List[Token]:
        while self.position < len(self.source):
            self._skip_whitespace()

            if not self._current_char():
                break

            if self._skip_comment():
                continue

            token = self._scan_token()
            if token:
                self.tokens.append(token)
            else:
                start_line = self.line
                start_col = self.column
                unknown_char = self._current_char()
                self._advance()
                self.tokens.append(
                    Token('UNKNOWN', unknown_char, start_line, start_col))

        return self.tokens
