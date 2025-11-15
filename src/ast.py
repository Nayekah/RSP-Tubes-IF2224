from abc import ABC
from typing import List, Optional
from src.tokens import Token


class ASTNode(ABC):
    def __init__(self, node_type: str):
        self.node_type = node_type
        self.children: List['ASTNode'] = []
        self.line: Optional[int] = None
        self.column: Optional[int] = None

    def add_child(self, child: 'ASTNode') -> None:
        if child is not None:
            self.children.append(child)

    def __repr__(self) -> str:
        return f"<{self.node_type}>"


class TerminalNode(ASTNode):
    def __init__(self, token: Token):
        super().__init__("terminal")
        self.token = token
        self.line = token.line if token else None
        self.column = token.column if token else None

    def __repr__(self) -> str:
        if self.token:
            return f"{self.token.token_type}({self.token.value})"
        return "TERMINAL(None)"


class NonTerminalNode(ASTNode):
    def __init__(self, node_type: str):
        super().__init__(node_type)

    def __repr__(self) -> str:
        return f"<{self.node_type}>"
