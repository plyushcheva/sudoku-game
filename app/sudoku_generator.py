from copy import deepcopy
import random
import numpy as np


def check_line(line, number, index):
    """  Check if a number is already present in given line """
    return number in line and index not in np.where(line == number)[0]


def valid_check(board, number, coordinates):
    """  Check if placing a number at specified coordinates is valid """

    # check column
    if check_line(board[:, coordinates[1]], number, coordinates[0]):
        return False

    # check row
    if check_line(board[coordinates[0], :], number, coordinates[1]):
        return False

    # checking the box
    box_x = coordinates[1] // 3
    box_y = coordinates[0] // 3
    box_slice = board[box_y * 3:(box_y + 1) * 3, box_x * 3:(box_x + 1) * 3]

    if number in box_slice:
        return False

    return True


def find_empty(board):
    """  Find the first empty cell on the board """

    for y in range(board.shape[0]):
        for x in range(board.shape[1]):
            if board[y, x] == 0:
                return y, x  # y = row , x = column
    return None


def generate_random_board(init_board):
    """  Generate a random valid Sudoku board """

    # end condition: getting to the end of the board - the function find_empty returns None
    find = find_empty(init_board)
    if find is None:
        return init_board
    else:
        row, col = find
    for _ in range(9):  # try 9 random numbers
        random_number = random.randint(1, 9)
        if valid_check(init_board, random_number, (row, col)):
            init_board[row, col] = random_number
            result = generate_random_board(init_board)
            if result is not None:
                return result

            init_board[row, col] = 0
    return None


def delete_cells(board, number):
    """  Delete a specified number of cells from the board """

    while number:
        row, col = random.randint(0, 8), random.randint(0, 8)
        if board[row, col] != 0:
            board[row, col] = 0
            number -= 1


def sudoku_generate(level):
    """  Generate a Sudoku board with the specified difficulty level """

    init_board = np.zeros((9, 9), dtype=int)
    result = generate_random_board(init_board)
    if result is not None:
        init_board = result

    full_board = deepcopy(init_board)
    # delete 30 cells for level 1, 40 for level 2, 50 for level 3
    delete_cells(init_board, 30 + 10 * (level - 1))
    # full board is a board with not deleted cells
    return full_board, init_board
