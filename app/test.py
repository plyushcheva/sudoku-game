import pygame
import numpy as np
from sudoku_generator import sudoku_generate
from choose_level import choose_level
from unittest.mock import patch, Mock

pygame.init()


def test_choose_level_button_1():
    """ check the functionality of button for level 1 """
    with patch("pygame.init"), \
            patch("pygame.mouse.get_pos", return_value=(70, 115)), \
            patch("pygame.event.get", return_value=[Mock(type=pygame.MOUSEBUTTONDOWN)]), \
            patch("choose_level.pygame.quit") as mock_quit:
        level = choose_level()

    mock_quit.assert_called_once()
    assert level == 1


def test_choose_level_button_2():
    """ check the functionality of button for level 2 """
    with patch("pygame.init"), \
            patch("pygame.mouse.get_pos", return_value=(150, 115)), \
            patch("pygame.event.get", return_value=[Mock(type=pygame.MOUSEBUTTONDOWN)]), \
            patch("choose_level.pygame.quit") as mock_quit:
        level = choose_level()

    mock_quit.assert_called_once()
    assert level == 2


def test_choose_level_button_3():
    """ check the functionality of button for level 3 """
    with patch("pygame.init"), \
            patch("pygame.mouse.get_pos", return_value=(230, 115)), \
            patch("pygame.event.get", return_value=[Mock(type=pygame.MOUSEBUTTONDOWN)]), \
            patch("choose_level.pygame.quit") as mock_quit:
        level = choose_level()

    mock_quit.assert_called_once()
    assert level == 3


def test_sudoku_generate_level_1():
    """ check exactly generating number of filled cells for every level """
    full_board, init_board = sudoku_generate(1)
    filled_cells = np.count_nonzero(init_board)
    assert filled_cells == 51


def test_sudoku_generate_level_2():
    full_board, init_board = sudoku_generate(2)
    filled_cells = np.count_nonzero(init_board)
    assert filled_cells == 41


def test_sudoku_generate_level_3():
    full_board, init_board = sudoku_generate(3)
    filled_cells = np.count_nonzero(init_board)
    assert filled_cells == 31
