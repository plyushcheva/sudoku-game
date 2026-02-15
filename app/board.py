from choose_level import *
from tile import Tile


class Board:
    """represents the Sudoku board"""

    def __init__(self, win, board, nrows, ncols, board_width, board_height, key, full_board):
        """ Initializes a Board object with the given parameters. """
        self.nrows = nrows  # number of rows on board
        self.ncols = ncols  # number of cols on board
        self.win = win
        self.board = board
        self.model = None  # model that stores the tile values
        self.board_width = board_width  # board width in pixels
        self.board_height = board_height  # board height in pixels
        self.gap = self.board_width / 9  # distance between gridlines
        self.selected = None  # currently selected row and col
        self.select_color = BLUE

        # Creating an array of tiles
        self.tiles = [[Tile(self.board[m][n], m, n, self.gap, key)
                       for m in range(self.nrows)] for n in range(self.ncols)]
        self.full_board = full_board
        self.update_model()

    def update_model(self):
        """Updating a model grid with values from the tiles"""
        self.model = [[self.tiles[m][n].value
                       for n in range(self.ncols)] for m in range(self.nrows)]

    def draw(self):
        """Draws the initial board consisting of all the gridlines,
        tiles and initial values"""

        # Draw all the gridlines
        for i in range(self.ncols + 1):
            if i % 3 == 0 and i != 0 and i != 9:
                linewidth = 5
            else:
                linewidth = 2
            pygame.draw.line(self.win, BLACK, (0, i * self.gap),
                             (self.board_width, i * self.gap), linewidth)
            pygame.draw.line(self.win, BLACK, (i * self.gap, 0),
                             (i * self.gap, self.board_height), linewidth)

        # Draw the tiles and their values
        for tile in [i for row in self.tiles for i in row]:
            tile.draw(self.win, self.select_color)

    def set_selected(self, row, col):
        """Updates the selected status of the selected tile and
        stores information of which row and column is selected"""

        # Reset all tiles to not selected
        for m in range(self.nrows):
            for n in range(self.ncols):
                self.tiles[m][n].selected = False

        self.selected = (row, col)
        self.tiles[row][col].selected = True

    def reset_selected(self):
        """Resets the selection of tiles to nothing selected"""

        # Reset all tiles to not selected
        for m in range(self.nrows):
            for n in range(self.ncols):
                self.tiles[m][n].selected = False

        self.selected = None

    def move_selection(self, direction):
        """Moves the selection box by input of a given arrow direction"""
        row, col = self.selected
        self.tiles[row][col].selected = False

        if direction == 'UP':
            self.selected = ((row - 1) % 9, col)
            self.tiles[(row - 1) % 9][col].selected = True
        elif direction == 'DOWN':
            self.selected = ((row + 1) % 9, col)
            self.tiles[(row + 1) % 9][col].selected = True
        elif direction == 'LEFT':
            self.selected = (row, (col - 1) % 9)
            self.tiles[row][(col - 1) % 9].selected = True
        elif direction == 'RIGHT':
            self.selected = (row, (col + 1) % 9)
            self.tiles[row][(col + 1) % 9].selected = True

    def click_to_rowcol(self, pos):
        """Takes the x, y position of the click and returns a row and column value"""
        x, y = pos

        if x < self.board_width and y < self.board_height:
            row = int(y // self.gap)
            col = int(x // self.gap)
            return row, col

        return None

    def place_value(self, value):
        """Checks if the given value is valid in the current tile and draws if true"""
        row, col = self.selected
        if self.tiles[row][col].value == 0:
            self.tiles[row][col].set_val(value)
            self.update_model()

            if self.model[row][col] == self.full_board[col][row]:
                return True
            else:
                self.tiles[row][col].set_val(0)
                self.update_model()
                return False

    def solve_in_gui(self):
        """Fills every empty cell in the GUI using the corresponding value from full_board"""

        self.update_model()
        for row in range(9):
            for col in range(9):
                if self.model[row][col] == 0:
                    self.model[row][col] = self.full_board[col][row]
                    self.tiles[row][col].set_val(self.model[row][col])
                    self.tiles[row][col].draw_solvestep(self.win, L_GREEN)
                    pygame.display.flip()
                    pygame.time.delay(10)

        # Keep the solution by not resetting the cells to 0 after solving
        return False

    def check_finish(self):
        """Simple check to see if all empty grid places are gone"""
        for i in range(self.nrows):
            for j in range(self.ncols):
                if self.tiles[i][j].value == 0:
                    return False
        return True
