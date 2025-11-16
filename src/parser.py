from typing import List, Optional
from src.tokens import Token
from src.ast import ASTNode, TerminalNode, NonTerminalNode


class SyntaxError(Exception):
    def __init__(self, message: str, line: int = None):
        self.message = message
        self.line = line
        super().__init__(self.format_message())

    def format_message(self) -> str:
        if self.line:
            return f"Syntax error at line {self.line}: {self.message}"
        return self.message


class Parser:
    def __init__(self):
        self.tokens = []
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

    def expect(self, type: str, value: str = None) -> Token:
        token = self.current_token()
        if token is None:
            raise SyntaxError(f"Syntax error: unexpected end of file, expected {type}")
        if token.type == "UNKNOWN":
            raise SyntaxError(f"unknown token '{token.value}'", token.line)
        if token.type != type:
            raise SyntaxError(
                f"unexpected token {token.type}({token.value}), expected {type}",
                token.line)
        if value and token.value.lower() != value.lower():
            raise SyntaxError(
                f"unexpected token {token.type}({token.value}), expected {type}({value})",
                token.line)
        return self.advance()

    def _require_match(self, node: NonTerminalNode, context: str):
        if not node.children:
            token = self.current_token()
            if token:
                raise SyntaxError(f"unexpected token {token.type}({token.value}) in {context}", token.line)
            else:
                raise SyntaxError(f"unexpected end of file in {context}")

    def parse(self, tokens: List[Token]) -> ASTNode:
        self.tokens = tokens
        self.current = 0
        return self._parse_program()


    def _parse_program(self) -> NonTerminalNode:
        """program = program_header block DOT"""

        node = NonTerminalNode("program")
        node.add_child(self._parse_program_header())
        node.add_child(self._parse_block())
        node.add_child(TerminalNode(self.expect("DOT")))

        return node

    def _parse_program_header(self) -> NonTerminalNode:
        """program_header = KEYWORD(program) IDENTIFIER SEMICOLON"""

        node = NonTerminalNode("program-header")
        node.add_child(TerminalNode(self.expect("KEYWORD", "program")))
        node.add_child(TerminalNode(self.expect("IDENTIFIER")))
        node.add_child(TerminalNode(self.expect("SEMICOLON")))

        return node

    def _parse_block(self) -> NonTerminalNode:
        """block = declaration_part compound_statement"""

        node = NonTerminalNode("block")
        node.add_child(self._parse_declaration_part())
        node.add_child(self._parse_compound_statement())

        return node

    def _parse_declaration_part(self) -> NonTerminalNode:
        """declaration_part = { const_declaration } { type_declaration } { var_declaration } { subprogram_declaration }"""

        node = NonTerminalNode("declaration-part")
        token = self.current_token()

        while token and token.type == "KEYWORD" and token.value.lower() == "konstanta":
            node.add_child(self._parse_const_declaration())
            token = self.current_token()

        while token and token.type == "KEYWORD" and token.value.lower() == "tipe":
            node.add_child(self._parse_type_declaration())
            token = self.current_token()

        while token and token.type == "KEYWORD" and token.value.lower() == "variabel":
            node.add_child(self._parse_var_declaration())
            token = self.current_token()

        while token and token.type == "KEYWORD" and token.value.lower() in ["prosedur", "fungsi"]:
            node.add_child(self._parse_subprogram_declaration())
            token = self.current_token()

        return node


    def _parse_const_declaration(self) -> NonTerminalNode:
        """const_declaration = KEYWORD(konstanta) IDENTIFIER RELATIONAL_OPERATOR(=) value SEMICOLON { IDENTIFIER RELATIONAL_OPERATOR(=) value SEMICOLON }"""
        
        node = NonTerminalNode("const-declaration")
        node.add_child(TerminalNode(self.expect("KEYWORD", "konstanta")))

        node.add_child(TerminalNode(self.expect("IDENTIFIER")))
        node.add_child(TerminalNode(self.expect("RELATIONAL_OPERATOR", "=")))
        node.add_child(self._parse_value())
        node.add_child(TerminalNode(self.expect("SEMICOLON")))

        token = self.current_token()

        while token and token.type == "IDENTIFIER":
            node.add_child(TerminalNode(self.expect("IDENTIFIER")))
            node.add_child(TerminalNode(self.expect("RELATIONAL_OPERATOR", "=")))
            node.add_child(self._parse_value())
            node.add_child(TerminalNode(self.expect("SEMICOLON")))
            token = self.current_token()

        return node

    def _parse_type_declaration(self) -> NonTerminalNode:
        """type_declaration = KEYWORD(tipe) IDENTIFIER RELATIONAL_OPERATOR(=) type_definition SEMICOLON { IDENTIFIER RELATIONAL_OPERATOR(=) type_definition SEMICOLON }"""

        node = NonTerminalNode("type-declaration")
        node.add_child(TerminalNode(self.expect("KEYWORD", "tipe")))

        node.add_child(TerminalNode(self.expect("IDENTIFIER")))
        node.add_child(TerminalNode(self.expect("RELATIONAL_OPERATOR", "=")))
        node.add_child(self._parse_type_definition())
        node.add_child(TerminalNode(self.expect("SEMICOLON")))

        token = self.current_token()

        while token and token.type == "IDENTIFIER":
            node.add_child(TerminalNode(self.expect("IDENTIFIER")))
            node.add_child(TerminalNode(self.expect("RELATIONAL_OPERATOR", "=")))
            node.add_child(self._parse_type_definition())
            node.add_child(TerminalNode(self.expect("SEMICOLON")))
            token = self.current_token()

        return node

    def _parse_type_definition(self) -> NonTerminalNode:
        """type_definition = LPARENTHESIS identifier_list RPARENTHESIS
                           | array_type
                           | record_type
                           | range
        """

        node = NonTerminalNode("type-definition")
        token = self.current_token()

        if token and token.type == "LPARENTHESIS":
            node.add_child(TerminalNode(self.expect("LPARENTHESIS")))
            node.add_child(self._parse_identifier_list())
            node.add_child(TerminalNode(self.expect("RPARENTHESIS")))
        elif token and token.type == "KEYWORD" and token.value.lower() == "larik":
            node.add_child(self._parse_array_type())
        elif token and token.type == "KEYWORD" and token.value.lower() == "rekaman":
            node.add_child(self._parse_record_type())
        else:
            node.add_child(self._parse_range())

        self._require_match(node, "type-definition")
        return node

    def _parse_var_declaration(self) -> NonTerminalNode:
        """var_declaration = KEYWORD(variabel) identifier_list COLON type SEMICOLON { identifier_list COLON type SEMICOLON }"""
        
        node = NonTerminalNode("var-declaration")
        node.add_child(TerminalNode(self.expect("KEYWORD", "variabel")))

        node.add_child(self._parse_identifier_list())
        node.add_child(TerminalNode(self.expect("COLON")))
        node.add_child(self._parse_type())
        node.add_child(TerminalNode(self.expect("SEMICOLON")))

        token = self.current_token()

        while token and token.type == "IDENTIFIER":
            node.add_child(self._parse_identifier_list())
            node.add_child(TerminalNode(self.expect("COLON")))
            node.add_child(self._parse_type())
            node.add_child(TerminalNode(self.expect("SEMICOLON")))
            token = self.current_token()

        return node

    def _parse_identifier_list(self) -> NonTerminalNode:
        """identifier_list = IDENTIFIER { COMMA IDENTIFIER }"""

        node = NonTerminalNode("identifier-list")
        node.add_child(TerminalNode(self.expect("IDENTIFIER")))

        token = self.current_token()

        while token and token.type == "COMMA":
            node.add_child(TerminalNode(self.expect("COMMA")))
            node.add_child(TerminalNode(self.expect("IDENTIFIER")))
            token = self.current_token()

        return node

    def _parse_subprogram_declaration(self) -> NonTerminalNode:
        """subprogram_declaration = procedure_declaration | function_declaration"""

        token = self.current_token()

        if token and token.type == "KEYWORD" and token.value.lower() == "prosedur":
            return self._parse_procedure_declaration()
        elif token and token.type == "KEYWORD" and token.value.lower() == "fungsi":
            return self._parse_function_declaration()
        else:
            if token:
                raise SyntaxError(f"unexpected token {token.type}({token.value}) in subprogram declaration", token.line)
            else:
                raise SyntaxError("unexpected end of file in subprogram declaration")


    def _parse_procedure_declaration(self) -> NonTerminalNode:
        """procedure_declaration = KEYWORD(prosedur) IDENTIFIER [ formal_parameter_list ] SEMICOLON block SEMICOLON"""
        
        node = NonTerminalNode("procedure-declaration")
        node.add_child(TerminalNode(self.expect("KEYWORD", "prosedur")))
        node.add_child(TerminalNode(self.expect("IDENTIFIER")))

        token = self.current_token()

        if token and token.type == "LPARENTHESIS":
            node.add_child(self._parse_formal_parameter_list())

        node.add_child(TerminalNode(self.expect("SEMICOLON")))
        node.add_child(self._parse_block())
        node.add_child(TerminalNode(self.expect("SEMICOLON")))

        return node

    def _parse_function_declaration(self) -> NonTerminalNode:
        """function_declaration = KEYWORD(fungsi) IDENTIFIER [ formal_parameter_list ] COLON type SEMICOLON block SEMICOLON"""
        
        node = NonTerminalNode("function-declaration")
        node.add_child(TerminalNode(self.expect("KEYWORD", "fungsi")))
        node.add_child(TerminalNode(self.expect("IDENTIFIER")))

        token = self.current_token()

        if token and token.type == "LPARENTHESIS":
            node.add_child(self._parse_formal_parameter_list())

        node.add_child(TerminalNode(self.expect("COLON")))
        node.add_child(self._parse_type())
        node.add_child(TerminalNode(self.expect("SEMICOLON")))
        node.add_child(self._parse_block())
        node.add_child(TerminalNode(self.expect("SEMICOLON")))

        return node

    def _parse_formal_parameter_list(self) -> NonTerminalNode:
        """formal_parameter_list = LPARENTHESIS parameter_group { SEMICOLON parameter_group } RPARENTHESIS"""
        
        node = NonTerminalNode("formal-parameter-list")
        node.add_child(TerminalNode(self.expect("LPARENTHESIS")))
        node.add_child(self._parse_parameter_group())
        
        token = self.current_token()

        while token and token.type == "SEMICOLON":
            node.add_child(TerminalNode(self.expect("SEMICOLON")))
            node.add_child(self._parse_parameter_group())
            token = self.current_token()

        node.add_child(TerminalNode(self.expect("RPARENTHESIS")))
        return node

    def _parse_parameter_group(self) -> NonTerminalNode:
        """parameter_group = [ KEYWORD(variabel) ] identifier_list COLON type"""

        node = NonTerminalNode("parameter-group")
        token = self.current_token()

        if token and token.type == "KEYWORD" and token.value.lower() == "variabel":
            node.add_child(TerminalNode(self.expect("KEYWORD", "variabel")))

        node.add_child(self._parse_identifier_list())
        node.add_child(TerminalNode(self.expect("COLON")))
        node.add_child(self._parse_type())

        return node


    def _parse_type(self) -> NonTerminalNode:
        """type = KEYWORD(integer) | KEYWORD(real) | KEYWORD(boolean) | KEYWORD(char) | KEYWORD(string) | array_type | IDENTIFIER"""

        node = NonTerminalNode("type")
        token = self.current_token()

        if token and token.type == "KEYWORD":
            keyword_lower = token.value.lower()
            if keyword_lower in ["integer", "real", "boolean", "char", "string"]:
                node.add_child(TerminalNode(self.expect("KEYWORD", keyword_lower)))
            elif keyword_lower == "larik":
                node.add_child(self._parse_array_type())
        elif token and token.type == "IDENTIFIER":
            node.add_child(TerminalNode(self.expect("IDENTIFIER")))

        self._require_match(node, "type")
        return node

    def _parse_record_type(self) -> NonTerminalNode:
        """record_type = KEYWORD(rekaman) identifier_list COLON type {SEMICOLON identifier_list COLON type} KEYWORD(selesai)"""

        node = NonTerminalNode("record-type")
        node.add_child(TerminalNode(self.expect("KEYWORD", "rekaman")))

        node.add_child(self._parse_identifier_list())
        node.add_child(TerminalNode(self.expect("COLON")))
        node.add_child(self._parse_type())

        token = self.current_token()
        while token and token.type == "SEMICOLON":
            node.add_child(TerminalNode(self.expect("SEMICOLON")))

            token = self.current_token()
            if token and token.type == "KEYWORD" and token.value.lower() == "selesai":
                break

            node.add_child(self._parse_identifier_list())
            node.add_child(TerminalNode(self.expect("COLON")))
            node.add_child(self._parse_type())
            token = self.current_token()

        node.add_child(TerminalNode(self.expect("KEYWORD", "selesai")))

        return node

    def _parse_array_type(self) -> NonTerminalNode:
        """array_type = KEYWORD(larik) LBRACKET range RBRACKET KEYWORD(dari) type"""

        node = NonTerminalNode("array-type")
        node.add_child(TerminalNode(self.expect("KEYWORD", "larik")))
        node.add_child(TerminalNode(self.expect("LBRACKET")))
        node.add_child(self._parse_range())
        node.add_child(TerminalNode(self.expect("RBRACKET")))
        node.add_child(TerminalNode(self.expect("KEYWORD", "dari")))
        node.add_child(self._parse_type())

        return node

    def _parse_range(self) -> NonTerminalNode:
        """range = expression RANGE_OPERATOR expression"""

        node = NonTerminalNode("range")
        node.add_child(self._parse_expression())
        node.add_child(TerminalNode(self.expect("RANGE_OPERATOR")))
        node.add_child(self._parse_expression())

        return node


    def _parse_compound_statement(self) -> NonTerminalNode:
        """compound_statement = KEYWORD(mulai) statement_list KEYWORD(selesai)"""

        node = NonTerminalNode("compound-statement")
        node.add_child(TerminalNode(self.expect("KEYWORD", "mulai")))
        node.add_child(self._parse_statement_list())
        node.add_child(TerminalNode(self.expect("KEYWORD", "selesai")))

        return node

    def _parse_statement_list(self) -> NonTerminalNode:
        """statement_list = statement { SEMICOLON statement }"""

        node = NonTerminalNode("statement-list")

        statement = self._parse_statement()
        if statement:
            node.add_child(statement)

        token = self.current_token()
        while token and token.type == "SEMICOLON":
            node.add_child(TerminalNode(self.expect("SEMICOLON")))
            statement = self._parse_statement()
            if statement:
                node.add_child(statement)
            token = self.current_token()

        return node

    def _parse_statement(self) -> Optional[NonTerminalNode]:
        """
        statement = [ assignment_statement
                  | if_statement
                  | while_statement
                  | for_statement
                  | case_statement
                  | repeat_statement
                  | procedure_function_call
                  | compound_statement ]
        """

        token = self.current_token()

        if not token:
            return None

        if token.type == "KEYWORD":
            keyword_lower = token.value.lower()

            if keyword_lower == "jika":
                return self._parse_if_statement()
            elif keyword_lower == "selama":
                return self._parse_while_statement()
            elif keyword_lower == "untuk":
                return self._parse_for_statement()
            elif keyword_lower == "kasus":
                return self._parse_case_statement()
            elif keyword_lower == "ulangi":
                return self._parse_repeat_statement()
            elif keyword_lower == "mulai":
                return self._parse_compound_statement()
            else:
                return None

        elif token.type == "IDENTIFIER":
            next_token = self.peek()

            if next_token and next_token.type == "LPARENTHESIS":
                return self._parse_procedure_function_call()
            elif next_token and next_token.type in ["ASSIGN_OPERATOR", "LBRACKET", "DOT"]:
                return self._parse_assignment_statement()
            else:
                return None
        else:
            return None

    def _parse_assignment_statement(self) -> NonTerminalNode:
        """assignment_statement = IDENTIFIER { LBRACKET expression RBRACKET } { DOT IDENTIFIER } ASSIGN_OPERATOR expression"""

        node = NonTerminalNode("assignment-statement")
        node.add_child(TerminalNode(self.expect("IDENTIFIER")))

        token = self.current_token()
        while token and token.type == "LBRACKET":
            node.add_child(TerminalNode(self.expect("LBRACKET")))
            node.add_child(self._parse_expression())
            node.add_child(TerminalNode(self.expect("RBRACKET")))
            token = self.current_token()

        while token and token.type == "DOT":
            node.add_child(TerminalNode(self.expect("DOT")))
            node.add_child(TerminalNode(self.expect("IDENTIFIER")))
            token = self.current_token()

        node.add_child(TerminalNode(self.expect("ASSIGN_OPERATOR")))
        node.add_child(self._parse_expression())

        return node

    def _parse_if_statement(self) -> NonTerminalNode:
        """if_statement = KEYWORD(jika) expression KEYWORD(maka) statement [ KEYWORD(selainitu) statement ]"""

        node = NonTerminalNode("if-statement")
        node.add_child(TerminalNode(self.expect("KEYWORD", "jika")))
        node.add_child(self._parse_expression())
        node.add_child(TerminalNode(self.expect("KEYWORD", "maka")))
        node.add_child(self._parse_statement())

        token = self.current_token()
        if token and token.type == "KEYWORD" and token.value.lower() == "selainitu":
            node.add_child(TerminalNode(self.expect("KEYWORD", "selainitu")))
            node.add_child(self._parse_statement())

        return node

    def _parse_while_statement(self) -> NonTerminalNode:
        """while_statement = KEYWORD(selama) expression KEYWORD(lakukan) statement"""

        node = NonTerminalNode("while-statement")
        node.add_child(TerminalNode(self.expect("KEYWORD", "selama")))
        node.add_child(self._parse_expression())
        node.add_child(TerminalNode(self.expect("KEYWORD", "lakukan")))
        node.add_child(self._parse_statement())

        return node

    def _parse_for_statement(self) -> NonTerminalNode:
        """for_statement = KEYWORD(untuk) IDENTIFIER ASSIGN_OPERATOR expression ( KEYWORD(ke) | KEYWORD(turunke) ) expression KEYWORD(lakukan) statement"""

        node = NonTerminalNode("for-statement")
        node.add_child(TerminalNode(self.expect("KEYWORD", "untuk")))
        node.add_child(TerminalNode(self.expect("IDENTIFIER")))
        node.add_child(TerminalNode(self.expect("ASSIGN_OPERATOR")))
        node.add_child(self._parse_expression())

        token = self.current_token()
        if token and token.type == "KEYWORD" and token.value.lower() in ["ke", "turunke"]:
            node.add_child(TerminalNode(self.expect("KEYWORD")))
        else:
            if token:
                raise SyntaxError(f"unexpected token {token.type}({token.value}), expected KEYWORD(ke) or KEYWORD(turunke)", token.line)
            else:
                raise SyntaxError("unexpected end of file, expected KEYWORD(ke) or KEYWORD(turunke)")

        node.add_child(self._parse_expression())
        node.add_child(TerminalNode(self.expect("KEYWORD", "lakukan")))
        node.add_child(self._parse_statement())

        return node

    def _parse_case_statement(self) -> NonTerminalNode:
        """ case_statement = KEYWORD(kasus) expression KEYWORD(dari) value COLON statement SEMICOLON { value COLON statement SEMICOLON } KEYWORD(selesai) """

        node = NonTerminalNode("case-statement")
        node.add_child(TerminalNode(self.expect("KEYWORD", "kasus")))
        node.add_child(self._parse_expression())
        node.add_child(TerminalNode(self.expect("KEYWORD", "dari")))

        node.add_child(self._parse_value())
        node.add_child(TerminalNode(self.expect("COLON")))
        node.add_child(self._parse_statement())
        node.add_child(TerminalNode(self.expect("SEMICOLON")))

        token = self.current_token()
        while token and token.type in ["INTEGER", "REAL", "EXP", "CHAR_LITERAL", "STRING_LITERAL"]:
            node.add_child(self._parse_value())
            node.add_child(TerminalNode(self.expect("COLON")))
            node.add_child(self._parse_statement())
            node.add_child(TerminalNode(self.expect("SEMICOLON")))
            token = self.current_token()

        node.add_child(TerminalNode(self.expect("KEYWORD", "selesai")))

        return node

    def _parse_repeat_statement(self) -> NonTerminalNode:
        """ repeat_statement = KEYWORD(ulangi) statement_list KEYWORD(sampai) expression """

        node = NonTerminalNode("repeat-statement")
        node.add_child(TerminalNode(self.expect("KEYWORD", "ulangi")))
        node.add_child(self._parse_statement_list())
        node.add_child(TerminalNode(self.expect("KEYWORD", "sampai")))
        node.add_child(self._parse_expression())

        return node

    def _parse_procedure_function_call(self) -> NonTerminalNode:
        """ procedure_function_call = IDENTIFIER LPARENTHESIS [ parameter_list ] RPARENTHESIS """

        node = NonTerminalNode("procedure-function-call")
        node.add_child(TerminalNode(self.expect("IDENTIFIER")))
        node.add_child(TerminalNode(self.expect("LPARENTHESIS")))

        token = self.current_token()
        if token and token.type != "RPARENTHESIS":
            node.add_child(self._parse_parameter_list())

        node.add_child(TerminalNode(self.expect("RPARENTHESIS")))

        return node

    def _parse_parameter_list(self) -> NonTerminalNode:
        """parameter_list = expression { COMMA expression }"""

        node = NonTerminalNode("parameter-list")

        node.add_child(self._parse_expression())

        token = self.current_token()
        while token and token.type == "COMMA":
            node.add_child(TerminalNode(self.expect("COMMA")))
            node.add_child(self._parse_expression())
            token = self.current_token()

        return node

    def _parse_expression(self) -> NonTerminalNode:
        """expression = simple_expression [ relational_operator simple_expression ]"""

        node = NonTerminalNode("expression")
        node.add_child(self._parse_simple_expression())

        token = self.current_token()
        if token and token.type == "RELATIONAL_OPERATOR":
            node.add_child(self._parse_relational_operator())
            node.add_child(self._parse_simple_expression())

        return node

    def _parse_simple_expression(self) -> NonTerminalNode:
        """ simple_expression = [ ARITHMETIC_OPERATOR(+) | ARITHMETIC_OPERATOR(-) ] term { additive_operator term } """

        node = NonTerminalNode("simple-expression")
        token = self.current_token()

        if token and token.type == "ARITHMETIC_OPERATOR" and token.value in ["+", "-"]:
            node.add_child(TerminalNode(self.expect("ARITHMETIC_OPERATOR")))

        node.add_child(self._parse_term())

        token = self.current_token()
        while token and ((token.type == "ARITHMETIC_OPERATOR" and token.value in ["+", "-"]) or (token.type == "LOGICAL_OPERATOR" and token.value.lower() == "atau")):
            node.add_child(self._parse_additive_operator())
            node.add_child(self._parse_term())
            token = self.current_token()

        return node

    def _parse_term(self) -> NonTerminalNode:
        """ term = factor { multiplicative_operator factor } """

        node = NonTerminalNode("term")
        node.add_child(self._parse_factor())

        token = self.current_token()
        while token and ((token.type == "ARITHMETIC_OPERATOR" and token.value in ["*", "/", "bagi", "mod"]) or (token.type == "LOGICAL_OPERATOR" and token.value.lower() == "dan")):
            node.add_child(self._parse_multiplicative_operator())
            node.add_child(self._parse_factor())
            token = self.current_token()

        return node

    def _parse_factor(self) -> NonTerminalNode:
        """ factor = IDENTIFIER { LBRACKET expression RBRACKET } { DOT IDENTIFIER }
                   | INTEGER
                   | REAL
                   | EXP
                   | CHAR_LITERAL
                   | STRING_LITERAL
                   | LPARENTHESIS expression RPARENTHESIS
                   | LOGICAL_OPERATOR(tidak) factor
                   | procedure_function_call
        """

        token = self.current_token()
        node = NonTerminalNode("factor")

        if token and token.type in ["INTEGER", "REAL", "EXP", "CHAR_LITERAL", "STRING_LITERAL"]:
            node.add_child(TerminalNode(self.advance()))
        elif token and token.type == "IDENTIFIER":
            next_token = self.peek()
            if next_token and next_token.type == "LPARENTHESIS":
                node.add_child(self._parse_procedure_function_call())
            else:
                node.add_child(TerminalNode(self.expect("IDENTIFIER")))

                token = self.current_token()
                while token and token.type == "LBRACKET":
                    node.add_child(TerminalNode(self.expect("LBRACKET")))
                    node.add_child(self._parse_expression())
                    node.add_child(TerminalNode(self.expect("RBRACKET")))
                    token = self.current_token()

                while token and token.type == "DOT":
                    node.add_child(TerminalNode(self.expect("DOT")))
                    node.add_child(TerminalNode(self.expect("IDENTIFIER")))
                    token = self.current_token()
        elif token and token.type == "LPARENTHESIS":
            node.add_child(TerminalNode(self.expect("LPARENTHESIS")))
            node.add_child(self._parse_expression())
            node.add_child(TerminalNode(self.expect("RPARENTHESIS")))
        elif token and token.type == "LOGICAL_OPERATOR" and token.value.lower() == "tidak":
            node.add_child(TerminalNode(self.expect("LOGICAL_OPERATOR", "tidak")))
            node.add_child(self._parse_factor())

        self._require_match(node, "factor")
        return node

    def _parse_relational_operator(self) -> TerminalNode:
        """ 
        relational_operator = RELATIONAL_OPERATOR(=)
                            | RELATIONAL_OPERATOR(<>)
                            | RELATIONAL_OPERATOR(<)
                            | RELATIONAL_OPERATOR(<=)
                            | RELATIONAL_OPERATOR(>)
                            | RELATIONAL_OPERATOR(>=)
        """
        return TerminalNode(self.expect("RELATIONAL_OPERATOR"))

    def _parse_additive_operator(self) -> TerminalNode:
        """ additive_operator = ARITHMETIC_OPERATOR(+) | ARITHMETIC_OPERATOR(-) | LOGICAL_OPERATOR(atau) """

        token = self.current_token()
        if token and token.type == "ARITHMETIC_OPERATOR":
            return TerminalNode(self.expect("ARITHMETIC_OPERATOR"))
        elif token and token.type == "LOGICAL_OPERATOR":
            return TerminalNode(self.expect("LOGICAL_OPERATOR"))
        else:
            if token:
                raise SyntaxError(f"unexpected token {token.type}({token.value}) in additive operator", token.line)
            else:
                raise SyntaxError("unexpected end of file in additive operator")

    def _parse_multiplicative_operator(self) -> TerminalNode:
        """
        multiplicative_operator = ARITHMETIC_OPERATOR(*)
                                | ARITHMETIC_OPERATOR(/)
                                | ARITHMETIC_OPERATOR(bagi)
                                | ARITHMETIC_OPERATOR(mod)
                                | LOGICAL_OPERATOR(dan)
        """

        token = self.current_token()
        if token and token.type == "ARITHMETIC_OPERATOR":
            return TerminalNode(self.expect("ARITHMETIC_OPERATOR"))
        elif token and token.type == "LOGICAL_OPERATOR":
            return TerminalNode(self.expect("LOGICAL_OPERATOR"))
        else:
            if token:
                raise SyntaxError(f"unexpected token {token.type}({token.value}) in multiplicative operator", token.line)
            else:
                raise SyntaxError("unexpected end of file in multiplicative operator")

    def _parse_value(self) -> TerminalNode:
        """ value = INTEGER | REAL | EXP | CHAR_LITERAL | STRING_LITERAL """

        token = self.current_token()
        if token and token.type in ["INTEGER", "REAL", "EXP", "CHAR_LITERAL", "STRING_LITERAL"]:
            return TerminalNode(self.advance())
        else:
            if token:
                raise SyntaxError(f"unexpected token {token.type}({token.value}) in value", token.line)
            else:
                raise SyntaxError("unexpected end of file in value")
