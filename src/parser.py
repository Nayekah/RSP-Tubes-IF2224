from typing import List, Optional
from src.tokens import Token
from ast import ASTNode, TerminalNode, NonTerminalNode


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
        return self._parse_program()


    def _parse_program(self) -> NonTerminalNode:
        # TODO:
        pass

    def _parse_program_header(self) -> NonTerminalNode:
        # TODO:
        pass

    def _parse_block(self) -> NonTerminalNode:
        # TODO:
        pass

    def _parse_declaration_part(self) -> NonTerminalNode:
        # TODO:
        pass


    def _parse_const_declaration(self) -> NonTerminalNode:
        # TODO:
        pass

    def _parse_type_declaration(self) -> NonTerminalNode:
        # TODO:
        pass

    def _parse_type_definition(self) -> NonTerminalNode:
        # TODO:
        pass

    def _parse_var_declaration(self) -> NonTerminalNode:
        # TODO:
        pass

    def _parse_identifier_list(self) -> NonTerminalNode:
        # TODO:
        pass

    def _parse_subprogram_declaration(self) -> NonTerminalNode:
        # TODO:
        pass


    def _parse_procedure_declaration(self) -> NonTerminalNode:
        # TODO:
        pass

    def _parse_function_declaration(self) -> NonTerminalNode:
        # TODO:
        pass

    def _parse_formal_parameter_list(self) -> NonTerminalNode:
        # TODO:
        pass

    def _parse_parameter_group(self) -> NonTerminalNode:
        # TODO:
        pass


    def _parse_type(self) -> NonTerminalNode:
        # TODO:
        pass

    def _parse_array_type(self) -> NonTerminalNode:
        # TODO:
        pass

    def _parse_range(self) -> NonTerminalNode:
        # TODO:
        pass


    def _parse_compound_statement(self) -> NonTerminalNode:
        # TODO:
        pass

    def _parse_statement_list(self) -> NonTerminalNode:
        # TODO:
        pass

    def _parse_statement(self) -> Optional[NonTerminalNode]:
        # TODO:
        pass

    def _parse_assignment_statement(self) -> NonTerminalNode:
        # TODO:
        pass

    def _parse_if_statement(self) -> NonTerminalNode:
        # TODO:
        pass

    def _parse_while_statement(self) -> NonTerminalNode:
        # TODO:
        pass

    def _parse_for_statement(self) -> NonTerminalNode:
        # TODO:
        pass

    def _parse_case_statement(self) -> NonTerminalNode:
        # TODO:
        pass

    def _parse_repeat_statement(self) -> NonTerminalNode:
        # TODO:
        pass

    def _parse_procedure_function_call(self) -> NonTerminalNode:
        # TODO:
        pass


    def _parse_parameter_list(self) -> NonTerminalNode:
        # TODO:
        pass

    def _parse_expression(self) -> NonTerminalNode:
        # TODO:
        pass

    def _parse_simple_expression(self) -> NonTerminalNode:
        # TODO:
        pass

    def _parse_term(self) -> NonTerminalNode:
        # TODO:
        pass

    def _parse_factor(self) -> NonTerminalNode:
        # TODO:
        pass

    def _parse_relational_operator(self) -> TerminalNode:
        # TODO:
        pass

    def _parse_additive_operator(self) -> TerminalNode:
        # TODO:
        pass

    def _parse_multiplicative_operator(self) -> TerminalNode:
        # TODO:
        pass

    def _parse_value(self) -> TerminalNode:
        # TODO:
        pass
