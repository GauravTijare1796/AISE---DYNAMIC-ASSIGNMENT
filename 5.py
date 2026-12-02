
# Assignment 5: Hill Climbing - N Queens
# With Input Validation and Random Restart

import random


def get_integer(prompt, minimum=1, maximum=None):
    while True:
        try:
            value = int(input(prompt))

            if value < minimum:
                print(f"Enter a value greater than or equal to {minimum}.")
                continue

            if maximum is not None and value > maximum:
                print(f"Maximum allowed value is {maximum}.")
                continue

            return value

        except ValueError:
            print("Invalid input! Enter a whole number.")


# Calculate number of attacking queen pairs
def calculate_conflicts(board):
    conflicts = 0
    n = len(board)

    for i in range(n):
        for j in range(i + 1, n):

            # Same row
            if board[i] == board[j]:
                conflicts += 1

            # Same diagonal
            if abs(board[i] - board[j]) == abs(i - j):
                conflicts += 1

    return conflicts


# Display chessboard
def display_board(board):
    n = len(board)

    print("\nChessboard:")

    for row in range(n):
        for col in range(n):
            if board[col] == row:
                print(" Q ", end="")
            else:
                print(" . ", end="")

        print()


# Hill Climbing algorithm
def hill_climbing(n, max_restarts):
    for restart in range(max_restarts + 1):

        # Random initial state: one queen per column
        board = [random.randint(0, n - 1) for _ in range(n)]

        while True:
            current_conflicts = calculate_conflicts(board)

            # Solution found
            if current_conflicts == 0:
                print("\nSolution Found!")
                print("Board Configuration:", board)
                print("Number of Conflicts:", current_conflicts)
                print("Random Restarts Used:", restart)

                display_board(board)
                return True

            best_board = board[:]
            best_score = current_conflicts

            # Explore neighboring states
            for col in range(n):
                original_row = board[col]

                for row in range(n):

                    if row == original_row:
                        continue

                    candidate = board[:]
                    candidate[col] = row

                    score = calculate_conflicts(candidate)

                    if score < best_score:
                        best_score = score
                        best_board = candidate

            # Local optimum reached
            if best_score >= current_conflicts:
                break

            board = best_board

    print("\nNo solution found within the given restarts.")
    return False


def main():
    print("\n--- Hill Climbing: N Queens Problem ---")

    n = get_integer("Enter number of queens (N): ", minimum=1)

    if n in [2, 3]:
        print("No solution exists for N = 2 or N = 3.")
        return

    if n == 1:
        print("\nSolution Found!")
        print("Board Configuration: [0]")
        print("Number of Conflicts: 0")
        display_board([0])
        return

    max_restarts = get_integer(
        "Enter maximum random restarts: ",
        minimum=0
    )

    hill_climbing(n, max_restarts)


if __name__ == "__main__":
    main()
