from typing import List, Optional
from src.tokens import Token
from src.ast import ASTNode, TerminalNode, NonTerminalNode


class SyntaxError(Exception):
    def __init__(self, message: str, line: int = None, column: int = None):
        self.message = message
        self.line = line
        self.column = column
        super().__init__(self.format_message())

    def format_message(self) -> str:
        if self.line and self.column:
            return f"Syntax error at line {self.line}, col {self.column}: {self.message}"
        return f"Syntax error: {self.message}"


class Parser:
    def __init__(self, tokens: List[Token]):
        self.tokens = tokens
        self.current = 0

    def current_token(self) -> Optional[Token]:
        if self.current < len(self.tokens):
            return self.tokens[self.current]
        return None

    def peek(self, offset: int = 1) -> Optional[Token]:
        pos = self.current + offset
        if pos < len(self.tokens):
            return self.tokens[pos]
        return None

    def advance(self) -> Token:
        token = self.current_token()
        self.current += 1
        return token

    def expect(self, token_type: str, value: str = None) -> Token:
        token = self.current_token()
        if token is None:
            raise SyntaxError(f"Unexpected end of file, expected {token_type}")
        if token.token_type != token_type:
            raise SyntaxError(
                f"unexpected token {token.token_type}({token.value}), expected {token_type}",
                token.line, token.column)
        if value and token.value.lower() != value.lower():
            raise SyntaxError(
                f"unexpected value '{token.value}', expected '{value}'",
                token.line, token.column)
        return self.advance()

    def parse(self) -> ASTNode:
        return self.parse_program()

    def parse_program(self) -> NonTerminalNode:
        # TODO: Person C
        pass

    def parse_program_header(self) -> NonTerminalNode:
        # TODO: Person C
        pass

    def parse_declaration_part(self) -> NonTerminalNode:
        # TODO: Person C
        pass

    def parse_const_declaration(self) -> NonTerminalNode:
        # TODO: Person C
        pass

    def parse_type_declaration(self) -> NonTerminalNode:
        # TODO: Person C
        pass

    def parse_var_declaration(self) -> NonTerminalNode:
        # TODO: Person C
        pass

    def parse_identifier_list(self) -> NonTerminalNode:
        # TODO: Person C
        pass

    def parse_type(self) -> NonTerminalNode:
        # TODO: Person C
        pass

    def parse_array_type(self) -> NonTerminalNode:
        # TODO: Person C
        pass

    def parse_range(self) -> NonTerminalNode:
        # TODO: Person C
        pass

    def parse_subprogram_declaration(self) -> NonTerminalNode:
        # TODO: Person C
        pass

    def parse_procedure_declaration(self) -> NonTerminalNode:
        # TODO: Person C
        pass

    def parse_function_declaration(self) -> NonTerminalNode:
        # TODO: Person C
        pass

    def parse_formal_parameter_list(self) -> NonTerminalNode:
        # TODO: Person C
        pass

    def parse_block(self) -> NonTerminalNode:
        # TODO: Person C
        pass

    def parse_compound_statement(self) -> NonTerminalNode:
        # TODO: Person B
        pass

    def parse_statement_list(self) -> NonTerminalNode:
        # TODO: Person B
        pass

    def parse_statement(self) -> Optional[NonTerminalNode]:
        # TODO: Person B
        pass

    def parse_assignment_statement(self) -> NonTerminalNode:
        # TODO: Person B
        pass

    def parse_if_statement(self) -> NonTerminalNode:
        # TODO: Person B
        pass

    def parse_while_statement(self) -> NonTerminalNode:
        # TODO: Person B
        pass

    def parse_for_statement(self) -> NonTerminalNode:
        # TODO: Person B
        pass

    def parse_case_statement(self) -> NonTerminalNode:
        # TODO: Person B
        pass

    def parse_repeat_statement(self) -> NonTerminalNode:
        # TODO: Person B
        pass

    def parse_procedure_call(self) -> NonTerminalNode:
        # TODO: Person B
        pass

    def parse_parameter_list(self) -> NonTerminalNode:
        # TODO: Person B
        pass

    def parse_expression(self) -> NonTerminalNode:
        # TODO: Person B
        pass

    def parse_simple_expression(self) -> NonTerminalNode:
        # TODO: Person B
        pass

    def parse_term(self) -> NonTerminalNode:
        # TODO: Person B
        pass

    def parse_factor(self) -> NonTerminalNode:
        # TODO: Person B
        pass

    def parse_function_call(self) -> NonTerminalNode:
        # TODO: Person B
        pass
