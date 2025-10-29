from collections import deque

class EightPuzzle:
    def __init__(self, board):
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
            return None  # move not possible

        new_board = self.board.copy()
        new_board[blank_pos], new_board[target] = new_board[target], new_board[blank_pos]
        return EightPuzzle(new_board)

    def is_solved(self):
        return self.board == [1, 2, 3, 4, 5, 6, 7, 8, 0]

    def __eq__(self, other):
        return self.board == other.board

    def __hash__(self):
        return hash(tuple(self.board))


def bfs_solver(start_puzzle):
    """
    Solve the 8-puzzle problem using BFS.
    Returns the path of moves from start to goal.
    """

    directions = ['up', 'down', 'left', 'right']
    visited = set()
    queue = deque()

    # Each element in queue: (puzzle_state, path_taken)
    queue.append((start_puzzle, []))
    visited.add(start_puzzle)

    while queue:
        current_puzzle, path = queue.popleft()

        if current_puzzle.is_solved():
            return path

        for move in directions:
            new_puzzle = current_puzzle.move(move)
            if new_puzzle and new_puzzle not in visited:
                visited.add(new_puzzle)
                queue.append((new_puzzle, path + [move]))

    return None  # No solution found


# Example initial state (scrambled)
start = EightPuzzle([1, 2, 3,
                     4, 0, 5,
                     6, 7, 8])

print("Initial state:")
start.display()

solution = bfs_solver(start)

if solution is None:
    print("No solution found.")
else:
    print(f"Solution found in {len(solution)} moves:")
    print(solution)

    # Show the moves
    puzzle = start
    for move in solution:
        puzzle = puzzle.move(move)
        print(f"Move: {move}")
        puzzle.display()
