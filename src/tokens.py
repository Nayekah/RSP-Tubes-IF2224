class Token:

    def __init__(self, type: str, value: str, line: int, column: int):
        self.type = type
        self.value = value
        self.line = line
        self.column = column

    def __str__(self) -> str:
        return f"{self.type}({self.value})"

    def __repr__(self) -> str:
        return f"Token({self.type}, {self.value}, line={self.line}, col={self.column})"
