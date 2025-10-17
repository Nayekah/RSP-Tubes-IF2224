class Token:

    def __init__(self, token_type: str, value: str, line: int, column: int):
        self.token_type = token_type
        self.value = value
        self.line = line
        self.column = column

    def __str__(self) -> str:
        return f"{self.token_type}({self.value})"

    def __repr__(self) -> str:
        return f"Token({self.token_type}, {self.value}, line={self.line}, col={self.column})"
