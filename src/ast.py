from abc import ABC
from typing import List, Optional
from src.tokens import Token


class ASTNode(ABC):
    def __init__(self, node_type: str):
        self.node_type = node_type
        self.children: List['ASTNode'] = []
        self.line: Optional[int] = None

    def add_child(self, child: 'ASTNode') -> None:
        if child is not None:
            self.children.append(child)

    def __str__(self, indent: str = "", is_last: bool = True) -> str:
        connector = "└── " if is_last else "├── "
        result = indent + connector + repr(self) + "\n"

        for i, child in enumerate(self.children):
            is_last_child = (i == len(self.children) - 1)
            extension = "    " if is_last else "│   "
            # Check if child is an ASTNode or a Token
            if isinstance(child, ASTNode):
                result += child.__str__(indent + extension, is_last_child)
            else:
                # Handle Token objects that don't have the extended __str__ signature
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
