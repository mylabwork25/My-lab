class EightPuzzle:
    def __init__(self, board):
        """
        board: list of 9 integers representing the puzzle state
        0 represents the blank tile.
        """
        if len(board) != 9:
            raise ValueError("Board must have exactly 9 elements")
        self.board = board

    def display(self):
        for i in range(0, 9, 3):
            print(self.board[i:i+3])
        print()

    def find_blank(self):
        return self.board.index(0)

    def move(self, direction):
        """
        Move the blank tile in the given direction.
        direction: 'up', 'down', 'left', or 'right'
        Returns True if move was successful, False otherwise.
        """
        blank_pos = self.find_blank()
        row, col = divmod(blank_pos, 3)

        if direction == 'up' and row > 0:
            target = blank_pos - 3
        elif direction == 'down' and row < 2:
            target = blank_pos + 3
        elif direction == 'left' and col > 0:
            target = blank_pos - 1
        elif direction == 'right' and col < 2:
            target = blank_pos + 1
        else:
            return False  # move not possible

        # Swap blank and target tile
        self.board[blank_pos], self.board[target] = self.board[target], self.board[blank_pos]
        return True

    def is_solved(self):
        return self.board == [1, 2, 3, 4, 5, 6, 7, 8, 0]

# Example usage
puzzle = EightPuzzle([1, 2, 3,
                      4, 0, 5,
                      6, 7, 8])

puzzle.display()

moves = ['right', 'down', 'left', 'up']
for move in moves:
    if puzzle.move(move):
        print(f"Moved {move}:")
        puzzle.display()
    else:
        print(f"Can't move {move}")

print("Solved?" , puzzle.is_solved())
