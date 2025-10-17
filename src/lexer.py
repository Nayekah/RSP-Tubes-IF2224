from typing import List, Optional
from src.dfa import DFA
from src.tokens import Token


class Lexer:

    def __init__(self, source_code: str, dfa_rules_file: str):
        # normalized crlf (idk why, been stucked here for 2 hours :')

        normalized = source_code.replace('\ufeff',
                                         '').replace('\r\n',
                                                     '\n').replace('\r', '\n')
        self.source = normalized

        self.position = 0
        self.line = 1
        self.column = 1
        self.tokens: List[Token] = []
        self.dfa = DFA(dfa_rules_file)

    def _current_char(self) -> str:
        return self.source[self.position] if self.position < len(
            self.source) else ''

    def _advance(self) -> None:
        if self.position < len(self.source):
            ch = self.source[self.position]
            if ch == '\n':
                self.line += 1
                self.column = 1
            else:
                self.column += 1
            self.position += 1

    def _skip_whitespace(self) -> None:
        while True:
            c = self._current_char()
            if c and c.isspace():
                self._advance()
                continue
            break

    def _scan_token(self) -> Optional[Token]:
        start_line = self.line
        start_col = self.column
        start_pos = self.position

        current_state = self.dfa.start_state

        last_final_state = None
        last_final_pos = None
        last_final_line = None
        last_final_col = None

        while True:
            ch = self._current_char()
            if ch == '':
                break

            ok, nxt = self.dfa.get_next_state(current_state, ch)

            # dead state
            if self.dfa.is_dead_state(nxt):
                break

            self._advance()
            current_state = nxt

            if self.dfa.is_final_state(current_state):
                last_final_state = current_state
                last_final_pos = self.position
                last_final_line = self.line
                last_final_col = self.column

        if last_final_state is not None:
            # go to last final state (derived from the Compilers Principles, Techniques, & Tools Second Edition)

            self.position = last_final_pos
            self.line = last_final_line
            self.column = last_final_col

            lexeme = self.source[start_pos:last_final_pos]
            tok_type = self.dfa.get_token_type(last_final_state, lexeme)

            # normalize lexeme for certain token types
            if tok_type in {
                    'KEYWORD', 'ARITHMETIC_OPERATOR', 'LOGICAL_OPERATOR'
            }:
                lexeme = lexeme.lower()

            return Token(tok_type, lexeme, start_line, start_col)

        self.position = start_pos
        self.line = start_line
        self.column = start_col

        ch = self._current_char()
        if ch:
            self._advance()
            return Token('UNKNOWN', ch, start_line, start_col)
        return None  # EOF

    def tokenize(self) -> List[Token]:
        while self.position < len(self.source):
            before = self.position

            self._skip_whitespace()
            if not self._current_char():
                break

            tok = self._scan_token()
            if tok is not None:
                self.tokens.append(tok)

            if self.position == before:
                ch = self._current_char()
                if not ch:
                    break
                self.tokens.append(Token('UNKNOWN', ch, self.line,
                                         self.column))
                self._advance()

        return self.tokens