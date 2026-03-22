class Point:
    def __init__(self, row, col):
        self.row = row
        self.col = col

    def __eq__(self, other):
        if type(other) is type(self):
            return self.row == other.row and self.col == other.col
        return False

    def __repr__(self):
        return f"(row: {self.row}, col: {self.col})"

    def __str__(self):
        return f"(row: {self.row}, col: {self.col})"

    def __hash__(self):
        return self.row * 31 + self.col