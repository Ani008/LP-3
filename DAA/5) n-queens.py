
n = int(input("Enter number of queens: "))

board = [[0 for j in range(n)] for i in range(n)]


# Check whether position is safe
def is_safe(row, col):

    # Check same column
    for i in range(row):
        if board[i][col] == 1:
            return False

    # Check upper left diagonal
    i = row - 1
    j = col - 1

    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i = i - 1
        j = j - 1

    # Check upper right diagonal
    i = row - 1
    j = col + 1

    while i >= 0 and j < n:
        if board[i][j] == 1:
            return False
        i = i - 1
        j = j + 1

    return True


# Place remaining queens
def solve(row):

    if row == n:
        return True

    for col in range(n):

        if is_safe(row, col):

            board[row][col] = 1

            if solve(row + 1):
                return True

            # Backtracking
            board[row][col] = 0

    return False


# Place first queen and solve remaining rows
found = False

for col in range(n):

    if is_safe(0, col):

        board[0][col] = 1

        if solve(1):
            found = True
            break

        board[0][col] = 0


# Print final board
if found:
    print("Solution:")
    for row in board:
        print(row)
else:
    print("No solution exists")


# VIVA QUESTIONS - 

# Q1. What is the N-Queens problem?
# A: It is a chessboard problem where N Queens must be placed on an N × N board. No two Queens should attack each other.

# Q2. Which technique is used to solve N-Queens?
# A: Backtracking is used to solve the N-Queens problem by trying different positions and removing invalid choices.

# Q3. What is Backtracking?
# A: Backtracking is an algorithm technique that tries possible solutions. If a solution fails, it goes back and tries another option.

# Q4. What are the attacking directions of a Queen?
# A: A Queen can attack horizontally, vertically and diagonally.

# Q5. What is a safe position?
# A: A safe position is a location where placing a Queen does not allow it to attack any previously placed Queen.

# Q6. What is the base condition in N-Queens?
# A: When all N Queens are successfully placed, the algorithm returns True. This indicates that a solution is found.

# Q7. What is the time complexity of N-Queens?
# A: The standard time complexity is O(N!), because we try different arrangements of Queens.

# Q8. What is the space complexity?
# A: O(N²), because we use an N × N matrix to represent the chessboard.

# Q9. What happens if a position is not safe?
# A: We reject that position and try another column. If necessary, we backtrack and remove the previously placed Queen.

# Q10. What are the applications of Backtracking?
# A: It is used in Sudoku solving, maze problems, N-Queens and puzzle-solving problems.