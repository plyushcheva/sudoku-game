import time
from choose_level import *
from sudoku_generator import sudoku_generate
from board import Board

pygame.init()


def time_format(secs):
    """ Convert time in seconds to nice format"""
    t = time.strftime("%M:%S", time.gmtime(secs))
    return t


def render_text_in_rect(window, font, text_list, rect, alignment="topright", offset=0):
    x, y = getattr(rect, alignment)

    for i, text in enumerate(text_list):
        rendered_text = font.render(text, True, BLACK)
        if alignment == "topright":
            window.blit(rendered_text,
                        rendered_text.get_rect(topright=(x + 15, y + i * 35 + offset)))
        elif alignment == "topleft":
            window.blit(rendered_text,
                        rendered_text.get_rect(topleft=(x + 15, y + i * 35 + offset)))


# Draw the window and everything displayed on it
def draw_window(window, board, time, mistakes):
    window.fill(WHITE)

    # Draw the time box
    timebox = pygame.Rect(720, 0, 270, 162)
    pygame.draw.rect(window, BLACK, timebox, 2)
    text = pygame.font.SysFont('Arial', 70).render(time_format(time), True, BLACK)
    text_rect = text.get_rect(center=timebox.center)
    window.blit(text, text_rect)

    # Draw the mistake box
    errbox = pygame.Rect(720, 160, 270, 81)
    pygame.draw.rect(window, BLACK, errbox, 2)
    text = pygame.font.SysFont('Arial', 40).render(f"Mistakes:  {mistakes}", True, BLACK)
    text_rect = text.get_rect(center=errbox.center)
    window.blit(text, text_rect)

    # Draw instructions box
    commbox = pygame.Rect(720, 239, 270, 323)
    pygame.draw.rect(window, BLACK, commbox, 2)

    vbox1 = pygame.Rect(720, 239, 135, 280)
    commands1 = ["LMB - ", "↑↓→← - ", "NUM - ", "ENTER - ",
                 "DEL - ", "R - ", "SPACE - ", "G - ", "ESC - "]
    render_text_in_rect(window, pygame.font.SysFont('Arial', 30),
                        commands1, vbox1, alignment="topright", offset=8)

    vbox2 = pygame.Rect(855, 239, 135, 402)
    commands2 = ["select", "select", "sketch", "guess", "clear", "restart", "solve", "new", "quit"]
    render_text_in_rect(window, pygame.font.SysFont('Arial', 30),
                        commands2, vbox2, alignment="topleft", offset=8)

    # Draw picture
    dogbox = pygame.Rect(720, 560, 270, 162)
    pygame.draw.rect(window, BLACK, dogbox, 2)
    window.blit(pygame.image.load('images/corgi2.png'), dogbox.topleft)

    # Draw the board
    board.draw()


def main():
    """Function that initialises the game"""
    global full_board

    pygame.init()

    w_width = 990
    w_height = 721
    b_width = 720
    b_height = 720
    nrow = ncol = 9

    # Initializing the window, board and starting parameters
    win = pygame.display.set_mode((w_width, w_height))
    pygame.display.set_caption("Sudoku")
    icon = pygame.image.load("images/icon.ico")
    pygame.display.set_icon(icon.convert())
    board = Board(win, init_board, nrow, ncol, b_width, b_height,
                  None, full_board)

    start = time.time()
    finished = False
    global key
    key = None
    mistakes = 0
    running = True
    while running:
        total_time = time.time() - start

        for event in pygame.event.get():
            if event.type == pygame.constants.QUIT:
                running = False
            if event.type == pygame.constants.KEYDOWN:
                board.select_color = BLUE
                if event.key == pygame.constants.K_1 or event.key == pygame.constants.K_KP1:
                    key = 1
                elif event.key == pygame.constants.K_2 or event.key == pygame.constants.K_KP2:
                    key = 2
                elif event.key == pygame.constants.K_3 or event.key == pygame.constants.K_KP3:
                    key = 3
                elif event.key == pygame.constants.K_4 or event.key == pygame.constants.K_KP4:
                    key = 4
                elif event.key == pygame.constants.K_5 or event.key == pygame.constants.K_KP5:
                    key = 5
                elif event.key == pygame.constants.K_6 or event.key == pygame.constants.K_KP6:
                    key = 6
                elif event.key == pygame.constants.K_7 or event.key == pygame.constants.K_KP7:
                    key = 7
                elif event.key == pygame.constants.K_8 or event.key == pygame.constants.K_KP8:
                    key = 8
                elif event.key == pygame.constants.K_9 or event.key == pygame.constants.K_KP9:
                    key = 9
                elif event.key == pygame.constants.K_UP:
                    key = 'UP'
                elif event.key == pygame.constants.K_DOWN:
                    key = 'DOWN'
                elif event.key == pygame.constants.K_LEFT:
                    key = 'LEFT'
                elif event.key == pygame.constants.K_RIGHT:
                    key = 'RIGHT'

                elif event.key == pygame.constants.K_ESCAPE:
                    running = False

                elif event.key == pygame.constants.K_SPACE:
                    if full_board is not None and not finished:
                        board.solve_in_gui()

                        if board.check_finish():
                            end_time = total_time

                            finished = True

                elif event.key == pygame.constants.K_r:
                    board = Board(win, board.board, nrow, ncol, b_width, b_height, key, full_board)
                    start = time.time()
                    mistakes = 0
                    finished = False
                    key = None

                elif event.key == pygame.constants.K_g:
                    full_board, new_board = sudoku_generate(LEVEL)
                    board = Board(win, new_board, nrow, ncol, b_width, b_height, key, full_board)
                    start = time.time()
                    mistakes = 0
                    finished = False
                    key = None

                elif event.key == pygame.constants.K_RETURN and board.selected and type(key) == int:
                    row, col = board.selected
                    if board.place_value(key):
                        board.select_color = L_GREEN
                    else:
                        mistakes += 1
                        board.tiles[row][col].temp_values.remove(key)
                        board.select_color = L_RED
                    key = None

                    # Game ends
                    if board.check_finish():
                        end_time = total_time
                        finished = True

                # Adds a temporary value to the selected tile
                if board.selected and type(key) == int:
                    row, col = board.selected
                    board.tiles[row][col].add_temp(key)

                # Clears the selected tile of temporary values
                if board.selected and event.key == pygame.constants.K_DELETE:
                    row, col = board.selected
                    board.tiles[row][col].temp_values = []  # clear temp_values
                    key = None

                # Removes the last value added to temporary values
                if board.selected and event.key == pygame.constants.K_BACKSPACE:
                    row, col = board.selected
                    # Removes the last value in the temporary value list
                    board.tiles[row][col].temp_values.pop(-1)
                    key = None

                # Moves the selection border
                if key in {'UP', 'DOWN', 'LEFT', 'RIGHT'}:
                    if board.selected:
                        board.move_selection(key)
                        key = None
                    else:
                        board.selected = (4, 4)
                        board.move_selection(key)
                        key = None

            if event.type == pygame.constants.MOUSEBUTTONDOWN:
                board.select_color = BLUE

                # Left click
                if event.button == 1:
                    pos = event.pos
                    on_board = board.click_to_rowcol(pos)

                    # Selects a tile if click was on the board
                    if on_board is not None:
                        board.set_selected(*on_board)
                        key = None
                    else:
                        board.reset_selected()
                        key = None

        # Draw the window
        if not finished:
            draw_window(win, board, total_time, mistakes)
        else:
            draw_window(win, board, end_time, mistakes)

        pygame.display.flip()


# call choose_level to get the difficulty level
LEVEL = choose_level()
full_board, init_board = sudoku_generate(LEVEL)

if __name__ == '__main__':
    main()
    pygame.quit()
