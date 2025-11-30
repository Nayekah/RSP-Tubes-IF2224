from src.ast import ASTNode, TerminalNode, NonTerminalNode
from src.symbol_table import SymbolTable
from typing import Optional, List

class SemanticError(Exception):
    def __init__(self, message: str, line: int = None):
        self.message = f"Semantic Error: {message}"
        if line:
            self.message += f" (Line {line})"
        super().__init__(self.message)

class SemanticAnalyzer:
    def __init__(self):
        self.symtab = SymbolTable()
        self.type_map = {
            "integer": 1, "real": 2, "boolean": 3, "char": 4, "string": 5
        }
        self.rev_type_map = {v: k for k, v in self.type_map.items()}

    def analyze(self, root: ASTNode):
        self.visit(root)
        return root, self.symtab

    def visit(self, node: ASTNode):
        if isinstance(node, TerminalNode):
            return self.visit_terminal(node)
        
        method_name = f"visit_{node.node_type.replace('-', '_')}"
        visitor = getattr(self, method_name, self.visit_children)
        return visitor(node)

    def visit_children(self, node: ASTNode):
        for child in node.children:
            self.visit(child)

    def visit_terminal(self, node: TerminalNode):
        tok_type = node.token.type
        if tok_type == "INTEGER": node.eval_type = "integer"
        elif tok_type == "REAL": node.eval_type = "real"
        elif tok_type == "STRING_LITERAL": node.eval_type = "string"
        elif tok_type == "KEYWORD" and node.token.value.lower() in ["true", "false"]:
            node.eval_type = "boolean"
        return node

    def visit_program(self, node: NonTerminalNode):
        self.visit_children(node)

    def visit_const_declaration(self, node: NonTerminalNode):
        i = 0
        children = node.children
        while i < len(children):
            child = children[i]
            if isinstance(child, TerminalNode) and child.token.type == "IDENTIFIER":
                const_name = child.token.value
                if i+2 < len(children):
                    val_node = children[i+2]
                    type_code = 1 # Default int
                    if isinstance(val_node, TerminalNode):
                        t_type = val_node.token.type
                        if t_type == "REAL": type_code = 2
                        elif t_type == "STRING_LITERAL": type_code = 5
                        elif t_type == "CHAR_LITERAL": type_code = 4
                        elif t_type == "KEYWORD" and val_node.token.value.lower() in ["true", "false"]:
                            type_code = 3
                    self.symtab.add_identifier(const_name, obj=0, type_idx=type_code)
                i += 4
            else:
                i += 1

    def visit_type_declaration(self, node: NonTerminalNode):
        current_id = None
        for child in node.children:
            if isinstance(child, TerminalNode) and child.token.type == "IDENTIFIER":
                current_id = child.token.value
            elif child.node_type == "type-definition":
                type_info = self._process_type_definition(child)
                self.symtab.add_identifier(current_id, obj=2, type_idx=type_info['type'], ref=type_info['ref'])

    def _process_type_definition(self, node: ASTNode) -> dict:
        first_child = node.children[0]
        if first_child.node_type == "record-type":
            block_idx = self.symtab.enter_block() 
            self.visit(first_child)
            self.symtab.exit_block()
            return {"type": 6, "ref": block_idx}
        elif first_child.node_type == "array-type":
            range_node = next(c for c in first_child.children if c.node_type == "range")
            type_node = next(c for c in first_child.children if c.node_type == "type")
            low, high = self._evaluate_range(range_node)
            elem_type_name = self._get_type_name(type_node)
            elem_type_idx = self.type_map.get(elem_type_name, 0)
            if elem_type_idx == 0:
                t_idx = self.symtab.lookup(elem_type_name)
                if t_idx > 0: elem_type_idx = self.symtab.get_tab(t_idx)['type']
            atab_idx = self.symtab.add_array_info(xtyp=1, etyp=elem_type_idx, low=low, high=high)
            return {"type": 7, "ref": atab_idx}
        return {"type": 0, "ref": 0}

    def visit_record_type(self, node: NonTerminalNode):
        current_ids = []
        i = 0
        children = node.children
        while i < len(children):
            child = children[i]
            if child.node_type == "identifier-list":
                current_ids = self._extract_ids(child)
            elif child.node_type == "type":
                type_name = self._get_type_name(child)
                type_code = self.type_map.get(type_name, 0)
                ref = 0
                if type_code == 0:
                    t_idx = self.symtab.lookup(type_name)
                    if t_idx > 0:
                        entry = self.symtab.get_tab(t_idx)
                        type_code = entry['type']
                        ref = entry['ref']
                if type_code != 0:
                    for field_name in current_ids:
                        self.symtab.add_identifier(field_name, obj=1, type_idx=type_code, ref=ref)
                current_ids = []
            i += 1

    def _evaluate_range(self, node: ASTNode):
        try:
            def get_val(expr_node):
                term = expr_node.children[0]
                factor = term.children[0].children[0]
                content = factor.children[0]
                if isinstance(content, TerminalNode):
                    if content.token.type == "IDENTIFIER":
                        idx = self.symtab.lookup(content.token.value)
                        if idx == 0: raise SemanticError(f"Undeclared constant: {content.token.value}")
                        return 10 
                    elif content.token.type == "INTEGER":
                        return int(content.token.value)
                return 0
            low = get_val(node.children[0])
            high = get_val(node.children[2])
            return low, high
        except:
            return 1, 10

    def visit_var_declaration(self, node: NonTerminalNode):
        ids = []
        for child in node.children:
            if child.node_type == "identifier-list":
                ids.extend(self._extract_ids(child))
            elif child.node_type == "type":
                type_name = self._get_type_name(child)
                type_code = 0
                ref = 0
                custom_idx = self.symtab.lookup(type_name)
                if custom_idx > 0:
                    entry = self.symtab.get_tab(custom_idx)
                    type_code = entry['type']
                    ref = entry['ref']
                else:
                    type_code = self.type_map.get(type_name, 0)
                
                if type_code != 0:
                    for var_name in ids:
                        self.symtab.add_identifier(var_name, obj=1, type_idx=type_code, ref=ref)
                ids = [] 

    def visit_procedure_declaration(self, node: NonTerminalNode):
        proc_id_node = node.children[1] 
        proc_id = proc_id_node.token.value
        self.symtab.add_identifier(proc_id, obj=3, type_idx=0)
        self.symtab.enter_block()
        for child in node.children:
            if child.node_type == "formal-parameter-list":
                self._process_parameters(child)
            elif child.node_type == "block":
                self.visit(child)
        self.symtab.exit_block()

    def visit_function_declaration(self, node: NonTerminalNode):
        func_id_node = node.children[1]
        func_id = func_id_node.token.value
        self.symtab.add_identifier(func_id, obj=4, type_idx=0)
        self.symtab.enter_block()
        for child in node.children:
            if child.node_type == "formal-parameter-list":
                self._process_parameters(child)
            elif child.node_type == "block":
                self.visit(child)
        self.symtab.exit_block()

    def _process_parameters(self, node: ASTNode):
        for child in node.children:
            if child.node_type == "parameter-group":
                ids = []
                type_code = 0
                for sub in child.children:
                    if sub.node_type == "identifier-list":
                        ids = self._extract_ids(sub)
                    elif sub.node_type == "type":
                        t_name = self._get_type_name(sub)
                        type_code = self.type_map.get(t_name, 1)
                for p_name in ids:
                    self.symtab.add_identifier(p_name, obj=1, type_idx=type_code)

    def visit_assignment_statement(self, node: NonTerminalNode):
        target_type, target_tab_idx = self._resolve_lhs(node)
        node.tab_index = target_tab_idx
        node.eval_type = target_type

        expr_node = node.children[-1]
        self.visit(expr_node)
        
        if target_type != "unknown" and expr_node.eval_type != "unknown":
            if target_type != expr_node.eval_type:
                if target_type == "real" and expr_node.eval_type == "integer":
                    pass
                else:
                    raise SemanticError(f"Type mismatch assignment: Cannot assign '{expr_node.eval_type}' to '{target_type}'", node.line)

    def _resolve_lhs(self, node: ASTNode) -> tuple[str, int]:
        first_child = node.children[0]
        name = first_child.token.value
        idx = self.symtab.lookup(name)
        if idx == 0:
            raise SemanticError(f"Undeclared identifier '{name}'", first_child.line)
            
        entry = self.symtab.get_tab(idx)
        obj_type = entry['obj']
        if obj_type not in [1, 4]: 
             raise SemanticError(f"Cannot assign to object type {obj_type}", first_child.line)

        curr_type_idx = entry['type']
        curr_ref = entry['ref']
        final_idx = idx
        
        i = 1
        children = node.children
        while i < len(children):
            child = children[i]
            if isinstance(child, TerminalNode) and child.token.type == "ASSIGN_OPERATOR":
                break
                
            if isinstance(child, TerminalNode) and child.token.type == "LBRACKET":
                if curr_type_idx != 7: 
                     raise SemanticError(f"Variable is not an array, cannot index", child.line)
                atab_info = self.symtab.get_atab(curr_ref)
                self.visit(children[i+1]) 
                if children[i+1].eval_type != "integer":
                    raise SemanticError("Array index must be integer", child.line)
                curr_type_idx = atab_info['etyp']
                curr_ref = atab_info['eref']
                i += 3 
                
            elif isinstance(child, TerminalNode) and child.token.type == "DOT":
                if curr_type_idx != 6:
                    raise SemanticError(f"Variable is not a record, cannot access field", child.line)
                field_name = children[i+1].token.value
                field_idx = self.symtab.lookup_in_block(field_name, curr_ref)
                if field_idx == 0:
                    raise SemanticError(f"Record has no field '{field_name}'", child.line)
                f_entry = self.symtab.get_tab(field_idx)
                curr_type_idx = f_entry['type']
                curr_ref = f_entry['ref']
                final_idx = field_idx
                i += 2 
            else:
                i += 1
        return self._idx_to_str(curr_type_idx), final_idx

    def visit_factor(self, node: NonTerminalNode):
        for child in node.children:
            self.visit(child)
        
        first = node.children[0]
        if isinstance(first, TerminalNode) and first.token.type == "IDENTIFIER":
             is_call = len(node.children) > 1 and node.children[1].node_type == "procedure-function-call"
             if is_call:
                  pass
             else:
                  try:
                      t_str, t_idx = self._resolve_lhs(node)
                      node.eval_type = t_str
                      node.tab_index = t_idx
                  except SemanticError as e:
                      name = first.token.value
                      idx = self.symtab.lookup(name)
                      if idx != 0:
                          entry = self.symtab.get_tab(idx)
                          if entry['obj'] == 0: # Constant
                              node.eval_type = self._idx_to_str(entry['type'])
                              node.tab_index = idx
                              return
                      raise e

        elif first.node_type == "procedure-function-call":
             node.eval_type = first.eval_type
        elif first.node_type == "expression":
             node.eval_type = first.eval_type
        elif isinstance(first, TerminalNode):
             node.eval_type = first.eval_type

    def visit_procedure_function_call(self, node: NonTerminalNode):
        id_node = node.children[0]
        name = id_node.token.value
        idx = self.symtab.lookup(name)
        if idx == 0:
             if name.lower() in ['writeln', 'write', 'readln']:
                 node.eval_type = "void"
                 return
             raise SemanticError(f"Undefined subprogram '{name}'", id_node.line)
        node.eval_type = "integer" 
        node.tab_index = idx

    def visit_expression(self, node: NonTerminalNode):
        self.visit_children(node)
        has_rel = any(c.token.type == "RELATIONAL_OPERATOR" for c in node.children if isinstance(c, TerminalNode))
        if has_rel:
            node.eval_type = "boolean"
        else:
            for c in node.children:
                if isinstance(c, NonTerminalNode):
                    node.eval_type = c.eval_type
                    break

    def visit_simple_expression(self, node: NonTerminalNode):
        self.visit_children(node)
        types = []
        for c in node.children:
            if c.node_type == "term":
                types.append(c.eval_type)
        
        if "real" in types:
            node.eval_type = "real"
        elif "string" in types:
            node.eval_type = "string"
        elif "boolean" in types:
            node.eval_type = "boolean"
        else:
            node.eval_type = "integer"

    def visit_term(self, node: NonTerminalNode):
        self.visit_children(node)
        types = []
        for c in node.children:
            if c.node_type == "factor":
                types.append(c.eval_type)
        
        is_real_div = False
        for child in node.children:
            if isinstance(child, TerminalNode) and child.token.type == "ARITHMETIC_OPERATOR" and child.token.value == "/":
                is_real_div = True

        if is_real_div or "real" in types:
            node.eval_type = "real"
        elif "boolean" in types:
            node.eval_type = "boolean"
        else:
            node.eval_type = "integer"

    def _extract_ids(self, node: ASTNode) -> list:
        ids = []
        for child in node.children:
            if isinstance(child, TerminalNode) and child.token.type == "IDENTIFIER":
                ids.append(child.token.value)
        return ids

    def _get_type_name(self, node: ASTNode) -> str:
        for child in node.children:
            if isinstance(child, TerminalNode) and child.token.type == "KEYWORD":
                return child.token.value.lower()
            elif isinstance(child, TerminalNode) and child.token.type == "IDENTIFIER":
                return child.token.value 
        return "integer"

    def _idx_to_str(self, idx: int) -> str:
        if idx == 6: return "record"
        if idx == 7: return "array"
        return self.rev_type_map.get(idx, "unknown")