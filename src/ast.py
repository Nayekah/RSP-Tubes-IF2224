from abc import ABC
from typing import List, Optional, Any
from src.tokens import Token

class ASTNode(ABC):
    def __init__(self, node_type: str):
        self.node_type = node_type
        self.children: List['ASTNode'] = []
        self.line: Optional[int] = None        
        self.eval_type: Optional[str] = None
        self.tab_index: Optional[int] = None
        self.val: Any = None

    def add_child(self, child: 'ASTNode') -> None:
        if child is not None:
            self.children.append(child)

    def __str__(self, indent: str = "", is_last: bool = True) -> str:
        connector = "└── " if is_last else "├── "
        
        extra_info = ""
        if self.eval_type:
            extra_info += f" [Type: {self.eval_type}]"
        if self.tab_index is not None:
            extra_info += f" [TabIdx: {self.tab_index}]"
            
        result = indent + connector + repr(self) + extra_info + "\n"

        for i, child in enumerate(self.children):
            is_last_child = (i == len(self.children) - 1)
            extension = "    " if is_last else "│   "
            
            if isinstance(child, ASTNode):
                result += child.__str__(indent + extension, is_last_child)
            else:
                connector_child = "└── " if is_last_child else "├── "
                result += indent + extension + connector_child + str(child) + "\n"

        return result

    def __repr__(self) -> str:
        return f"<{self.node_type}>"


class TerminalNode(ASTNode):
    def __init__(self, token: Token):
        super().__init__("terminal")
        self.token = token
        self.line = token.line if token else None

    def __repr__(self) -> str:
        if self.token:
            return f"{self.token.type}({self.token.value})"
        return "TERMINAL(None)"


class NonTerminalNode(ASTNode):
    def __init__(self, node_type: str):
        super().__init__(node_type)

    def __repr__(self) -> str:
        return f"<{self.node_type}>"