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
        return Tokens

    def expect(self, type: str, valu: str = None) -> Token:
        token = self.current_token()
        if token is None:
            raise SyntaxError(f"Unexpected end of file, expected {type}")
        if token.type != type:
            raise SyntaxError(
                f"unexpected token {token.type}({token.value}), expected {type}",
                token.line, token.column)
        if value and token.value.lower() != value.lower():
            raise SyntaxError(
                f"unexpected value '{token.value}', expected '{value}'",
                token.line, token.column)
        return self.advance()

    def parse(self) -> ASTNode:
        return self._parse_program()1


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

        while token and \
              token.type == "KEYWORD" and \
              token.value.lower() == "konstanta":
            
            node.add_child(self._parse_const_declaration())

        while token and \
              token.type == "KEYWORD" and \
              token.value.lower() == "tipe":
            
            node.add_child(self._parse_type_declaration())

        while token and \
              token.type == "KEYWORD" and \
              token.value.lower() == "variabel":
            
            node.add_child(self._parse_var_declaration())

        while token and \
              token.type == "KEYWORD" and \
              token.value.lower() in ["prosedur", "fungsi"]:
            
            node.add_child(self._parse_subprogram_declaration())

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

        return node

    def _parse_identifier_list(self) -> NonTerminalNode:
        """identifier_list = IDENTIFIER { COMMA IDENTIFIER }"""
        
        node = NonTerminalNode("identifier-list")
        node.add_child(TerminalNode(self.expect("IDENTIFIER")))

        token = self.current_token()

        while token and token.type == "COMMA":
            node.add_child(TerminalNode(self.expect("COMMA")))
            node.add_child(TerminalNode(self.expect("IDENTIFIER")))

        return node

    def _parse_subprogram_declaration(self) -> NonTerminalNode:
        """subprogram_declaration = procedure_declaration | function_declaration"""
        
        token = self.current_token()

        if token and token.type == "KEYWORD" and token.value.lower() == "prosedur":
            return self._parse_procedure_declaration()
        else:
            return self._parse_function_declaration()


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

        node.add_child(TerminalNode(self.expect("RPARENTHESIS")))
        return node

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
        """for_statement = KEYWORD(untuk) IDENTIFIER ASSIGN_OPERATOR expression ( KEYWORD(ke) | KEYWORD(turunke) ) expression KEYWORD(lakukan) statement"""
        node = NonTerminalNode("for-statement")
        node.add_child(TerminalNode(self.expect("KEYWORD", "untuk")))
        node.add_child(TerminalNode(self.expect("IDENTIFIER")))
        node.add_child(TerminalNode(self.expect("ASSIGN_OPERATOR")))
        node.add_child(self._parse_expression())
    
        token = self.current_token()
        if token and token.type == "KEYWORD" and token.value.lower() in ["ke", "turunke"]:
            node.add_child(TerminalNode(self.expect("KEYWORD")))
    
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

        node = NonTerminalNode("repeat_statement")
        node.add_child(TerminalNode(self.expect("KEYWORD", "ulangi")))
        node.add_child(self._parse_statement_list())
        node.add_child(TerminalNode(self.expect("KEYWORD", "sampai")))
        node.add_child(self._parse_expression())

    def _parse_procedure_function_call(self) -> NonTerminalNode:
        """ procedure_function_call = IDENTIFIER LPARENTHESIS [ parameter_list ] RPARENTHESIS """
        
        node = NonTerminalNode("procedure_function_call")
        node.add_child(TerminalNode(self.expect("IDENTIFIER")))
        node.add_child(TerminalNode(self.expect("LPARENTHESIS")))

        token = self.current_token()
        if token and token.type != "RPARENTHESIS":
            node.add_child(self._parse_parameter_list())
        
        node.add_child(TerminalNode(self.expect("RPARENTHESIS")))

        return node

    def _parse_parameter_list(self) -> NonTerminalNode:
        """parameter_list = expression { COMMA expression }"""
        token = self.current_token()
        node = NonTerminalNode("parameter_list")

        node.add_child(self._parse_expression())
        
        token = self.current_token()
        while token and token.type == "COMMA":
            node.add_child(TerminalNode(self.expect("COMMA")))
            node.add_child(self._parse_simple_expression())
            token = self.current_token()

        return node

    def _parse_expression(self) -> NonTerminalNode:
        """expression = simple_expression [ relational_operator simple_expression ]"""
        token = self.current_token()
        node = NonTerminalNode("expression")
        
        node.add_child(self._parse_simple_expression())

        token = self.current_token()
        if token.type == "RELATIONAL_OPERATOR":
            node.add_child(self._parse_relational_operator())
            node.add_child(self._parse_simple_expression())

        return node

    def _parse_simple_expression(self) -> NonTerminalNode:
        """ simple_expression = [ ARITHMETIC_OPERATOR(+) | ARITHMETIC_OPERATOR(-) ] term { additive_operator term } """

        token = self.current_token()
        node = NonTerminalNode("simple_expression")

        if token.type == "ARITHMETIC_OPERATOR" and token.value in ["+", "-"]:
            node.add_child(TerminalNode(self.expect("ARITHMETIC_OPERATOR")))

        node.add_child(self._parse_term())

        token = self.current_token()
        while token:
            if token.type == "ARITHMETIC_OPERATOR" and token.value in ["+", "-"]:
                node.add_child(self._parse_additive_operator())
                node.add_child(self._parse_term())
            elif token.type == "LOGICAL_OPERATOR" and token.value.lower() == "atau":
                node.add_child(self._parse_additive_operator())
                node.add_child(self._parse_term())
            else:
                break
            token = self.current_token()

        return node

    def _parse_term(self) -> NonTerminalNode:
        """ term = factor { multiplicative_operator factor } """
        
        token = self.current_token()
        node = NonTerminalNode("term")
        node.add_child(self._parse_factor())
        while token:
            if token.type == "ARITHMETIC_OPERATOR" and token.value in ["*". "/", "bagi", "mod"]:
                node.add_child(self._parse_multiplicative_operator())
                node.add_child(self._parse_factor())
            elif token.type == "LOGICAL_OPERATOR" and token.value.lower() == "dan":
                node.add_child(self._parse_multiplicative_operator())
                node.add_child(self._parse_factor())
            else:
                break;
            token = self.current_token()
        return node

    def _parse_factor(self) -> NonTerminalNode:
        """ factor = IDENTIFIER [ LBRACKET expression RBRACKET ]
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
        if token.type in ["INTEGER", "REAL", "EXP", "CHAR_LITERAL", "STRING_LITERAL"]:
            node.add_child(self.advance())
        elif token.type == "IDENTIFIER":
            next_token = self.peek()
            node.add_child(TerminalNode(self.expect("IDENTIFIER")))
            if next_token.type == "LBRACKET":
                node.add_child(TerminalNode(self.expect("LBRACKET")))
                node.add_child(self._parse_expression())
                node.add_child(TerminalNode(self.expect("RBRACKET")))
            elif next_token.type == "LPARENTHESIS":
                node.add_child(self._parse_procedure_function_call)
        elif token.type == "LPARENTHESIS":
            node.add_child(TerminalNode(self.expect("LPARENTHESIS")))
            node.add_child(self._parse_expression())
        elif token.type == "LOGICAL_OPERATOR" and token.value.lower() == "tidak":
            node.add_child(TerminalNode("LOGICAL_OPERATOR", "tidak"))
            node.add_child(self._parse_factor())

        return node

    def _parse_relational_operator(self) -> TerminalNode:
        """ relational_operator = RELATIONAL_OPERATOR(=) 
                    | RELATIONAL_OPERATOR(<>) 
                    | RELATIONAL_OPERATOR(<) 
                    | RELATIONAL_OPERATOR(<=) 
                    | RELATIONAL_OPERATOR(>) 
                    | RELATIONAL_OPERATOR(>=)
        """
        token = self.current_token()

        if token and token.type == "RELATIONAL_OPERATOR" and token.value in ["=", "<>", "<", "<=", ">", ">="]:
            return TerminalNode(self.expect("RELATIONAL_OPERATOR"))

    def _parse_additive_operator(self) -> TerminalNode:
        """ additive_operator = ARITHMETIC_OPERATOR(+) | ARITHMETIC_OPERATOR(-) | LOGICAL_OPERATOR(atau) """
        
        token = self.current_token()
        if token and token.type == "ARITHMETIC_OPERATOR" and token.value in ["+", "-"]:
            return TerminalNode(self.expect("ARITHMETIC_OPERATOR"))
        elif token and token.type == "LOGICAL_OPERATOR" and token.value == "atau":
            return TerminalNode(self.expect("LOGICAL_OPERATOR", "atau"))

    def _parse_multiplicative_operator(self) -> TerminalNode:
        """ multiplicative_operator = ARITHMETIC_OPERATOR(*) 
                        | ARITHMETIC_OPERATOR(/) 
                        | ARITHMETIC_OPERATOR(bagi) 
                        | ARITHMETIC_OPERATOR(mod) 
                        | LOGICAL_OPERATOR(dan)
        """"
        token = self.current_token()
        if token and token.type == "ARITHMETIC_OPERATOR" and token.value in ["*", "/", "bagi", "mod"]:
            return TerminalNode(self.expect("ARITHMETIC_OPERATOR"))
        elif token and token.type == "LOGICAL_OPERATOR" and token.value.lower() = "and":
            return TerminalNode(self.expect("LOGICAL_OPERATOR", "dan"))


    def _parse_value(self) -> TerminalNode:
        """ value = INTEGER | REAL | EXP | CHAR_LITERAL | STRING_LITERAL """"

        token = self.current_token()
        if token.type in ["INTEGER", "REAL", "EXP", "CHAR_LITERAL", "STRING_LITERAL"]:
            return TerminalNode(self.advance())
