import sys
import pygame

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
L_GREEN = (0, 255, 0)
L_RED = (255, 0, 0)
GRAY = (211, 211, 211)
BLUE = (0, 64, 255)

X = 300
Y = 300
size = (X, Y)
window = pygame.display.set_mode(size)


def draw_button(left, top, color, text_in_button):
    """Draw a button on the window"""
    rect_size = pygame.Rect(left, top, 60, 30)
    pygame.draw.rect(window, color, rect_size)  # left, top, width, height
    pygame.draw.rect(window, BLACK, rect_size, 3)
    font_button = pygame.font.SysFont('CalibriBold', 25)
    text_button = font_button.render(text_in_button, True, BLACK, )
    text_rect_button = text_button.get_rect()
    text_rect_button.center = (left + 30, top + 15)
    window.blit(text_button, text_rect_button)


def choose_level():
    """Displays a window for choosing the difficulty level"""

    level = 0
    font = pygame.font.SysFont('CalibriBold', 35)
    text = font.render('difficulty level', True, BLACK, WHITE)
    text_rect = text.get_rect()
    text_rect.center = (X // 2, Y // 2 - 80)

    image = pygame.image.load("images/corgi1.png")
    image_rect = image.get_rect()
    image_rect.center = (X // 2, Y // 2 + 70)

    pygame.display.set_caption("Sudoku")
    icon = pygame.image.load("images/icon.ico")

    pygame.display.set_icon(icon.convert())

    done = True
    while done:
        window.fill(WHITE)
        window.blit(text, text_rect)
        window.blit(image, image_rect)
        draw_button(40, 100, GRAY, "1")
        draw_button(120, 100, GRAY, "2")
        draw_button(200, 100, GRAY, "3")
        pos = pygame.mouse.get_pos()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if (40 <= pos[0] <= 100) and (100 <= pos[1] <= 130):
                    level = 1
                if (120 <= pos[0] <= 180) and (100 <= pos[1] <= 130):
                    level = 2
                if (200 <= pos[0] <= 260) and (100 <= pos[1] <= 130):
                    level = 3
                if level != 0:
                    pygame.quit()
                    return level

            pygame.display.update()
