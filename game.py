# import random

# matrix = [[0 for _ in range(4)] for _ in range(4)]


# # Add a random number
# def add_num(matrix):
#     empty_cells = []

#     for i in range(4):
#         for j in range(4):
#             if matrix[i][j] == 0:
#                 empty_cells.append((i, j))

#     if empty_cells:
#         i, j = random.choice(empty_cells)
#         matrix[i][j] = 2


# # Slide one row to the left
# def slide_left(row):
#     new_row = [n for n in row if n != 0]

#     result = []
#     i = 0

#     while i < len(new_row):
#         if i + 1 < len(new_row) and new_row[i] == new_row[i + 1]:
#             result.append(new_row[i] * 2)
#             i += 2
#         else:
#             result.append(new_row[i])
#             i += 1

#     result += [0] * (4 - len(result))
#     return result


# # Move left
# def move_left(matrix):
#     for i in range(4):
#         matrix[i] = slide_left(matrix[i])


# # Move right
# def move_right(matrix):
#     for i in range(4):
#         row = matrix[i][::-1]
#         row = slide_left(row)
#         matrix[i] = row[::-1]


# # Move upward
# def move_upward(matrix):
#     for j in range(4):
#         column = [matrix[i][j] for i in range(4)]
#         column = slide_left(column)

#         for i in range(4):
#             matrix[i][j] = column[i]


# # Move downward
# def move_downward(matrix):
#     for j in range(4):
#         column = [matrix[i][j] for i in range(4)]
#         column = slide_left(column[::-1])[::-1]

#         for i in range(4):
#             matrix[i][j] = column[i]


# # Check whether moves are possible
# def check_gamemoves(matrix):
#     for i in range(4):
#         for j in range(4):

#             if matrix[i][j] == 0:
#                 return True

#             if i + 1 < 4 and matrix[i][j] == matrix[i + 1][j]:
#                 return True

#             if j + 1 < 4 and matrix[i][j] == matrix[i][j + 1]:
#                 return True

#     return False


# # Start the game
# add_num(matrix)

# while True:

#     # Display matrix
#     print("\n2048 GAME")

#     for row in matrix:
#         print(row)

#     # Check game over
#     if not check_gamemoves(matrix):
#         print("Game Over!")
#         break

#     # Take user input
#     move = input("Enter move (a/d/w/s) or q to quit: ").lower()

#     if move == "q":
#         print("Thanks for playing!")
#         break

#     # Save original matrix
#     old_matrix = [row[:] for row in matrix]

#     # Perform movement
#     if move == "a":
#         move_left(matrix)

#     elif move == "d":
#         move_right(matrix)

#     elif move == "w":
#         move_upward(matrix)

#     elif move == "s":
#         move_downward(matrix)

#     else:
#         print("Invalid move!")
#         continue

#     # Check whether matrix changed
#     if old_matrix != matrix:
#         add_num(matrix)
#     else:
#         print("No movement possible in that direction!")



import random

SIZE = 4


# Create a new 4x4 game board
def create_matrix():
    matrix = [[0 for _ in range(SIZE)] for _ in range(SIZE)]

    add_num(matrix)
    add_num(matrix)

    return matrix


# Add a random 2 or 4 to an empty cell
def add_num(matrix):
    empty_cells = []

    for i in range(SIZE):
        for j in range(SIZE):
            if matrix[i][j] == 0:
                empty_cells.append((i, j))

    if empty_cells:
        i, j = random.choice(empty_cells)
        matrix[i][j] = 4 if random.random() < 0.1 else 2


# Slide one row to the left
def slide_left(row):
    # Remove all zeros
    numbers = [n for n in row if n != 0]

    result = []
    i = 0

    # Merge matching neighboring numbers
    while i < len(numbers):

        if i + 1 < len(numbers) and numbers[i] == numbers[i + 1]:
            result.append(numbers[i] * 2)
            i += 2

        else:
            result.append(numbers[i])
            i += 1

    # Fill remaining spaces with zeros
    result += [0] * (SIZE - len(result))

    return result


# Move all rows left
def move_left(matrix):
    for i in range(SIZE):
        matrix[i] = slide_left(matrix[i])


# Move all rows right
def move_right(matrix):
    for i in range(SIZE):
        reversed_row = matrix[i][::-1]
        matrix[i] = slide_left(reversed_row)[::-1]


# Move all columns upward
def move_upward(matrix):
    for j in range(SIZE):

        column = [matrix[i][j] for i in range(SIZE)]

        column = slide_left(column)

        for i in range(SIZE):
            matrix[i][j] = column[i]


# Move all columns downward
def move_downward(matrix):
    for j in range(SIZE):

        column = [matrix[i][j] for i in range(SIZE)]

        column = slide_left(column[::-1])[::-1]

        for i in range(SIZE):
            matrix[i][j] = column[i]


# Check whether any moves are possible
def check_gamemoves(matrix):

    for i in range(SIZE):
        for j in range(SIZE):

            # Empty cell means a move is possible
            if matrix[i][j] == 0:
                return True

            # Check the cell below
            if i + 1 < SIZE:
                if matrix[i][j] == matrix[i + 1][j]:
                    return True

            # Check the cell to the right
            if j + 1 < SIZE:
                if matrix[i][j] == matrix[i][j + 1]:
                    return True

    return False


# Check whether the player has won
def check_win(matrix):
    for row in matrix:
        if 2048 in row:
            return True

    return False


# Make a move in the requested direction
def make_move(matrix, direction):

    old_matrix = [row[:] for row in matrix]

    if direction == "left":
        move_left(matrix)

    elif direction == "right":
        move_right(matrix)

    elif direction == "up":
        move_upward(matrix)

    elif direction == "down":
        move_downward(matrix)

    else:
        return False, False

    # Check whether the board actually changed
    moved = old_matrix != matrix

    # Add a new tile only after a successful move
    if moved:
        add_num(matrix)

    return moved, True
