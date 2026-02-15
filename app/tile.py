from choose_level import *

pygame.init()


class Tile:
    """ represents a single tile in the Sudoku grid"""

    def __init__(self, value, row, col, gap, key):
        self.value = value
        self.row = row
        self.col = col
        self.gap = gap
        self.temp_values = []
        self.selected = False
        self.x = self.row * self.gap
        self.y = self.col * self.gap
        self.tile_rect = pygame.Rect(self.x + 1, self.y + 1, self.gap, self.gap)

        self.key = key

    def set_val(self, value):
        """Sets the value of the tile"""
        self.value = value

    def add_temp(self, value):
        """ add a temporary value to the tile"""
        if value not in self.temp_values and len(self.temp_values) < 4:
            self.temp_values.append(value)
        else:
            if value not in self.temp_values:
                self.temp_values[-1] = value

    def draw(self, window, select_color=BLUE):
        """Draws the tile and the corresponding value within it"""

        # Draws temporary values
        if self.value == 0 and len(self.temp_values) != 0:
            xpos, ypos = self.tile_rect.topleft

            x = 0
            for tempval in self.temp_values:
                metric = pygame.font.SysFont('Arial', 30).metrics(str(tempval))
                text = pygame.font.SysFont('Arial', 30).render(str(tempval), True, GRAY)

                # Only highlight the value that is currently selected
                if tempval != self.key or not self.selected:
                    text.set_alpha(127)

                text_rect = text.get_rect(center=(xpos + x + 13, ypos + 18))
                window.blit(text, text_rect)

                x += metric[0][-1]

        # Draw the set value
        elif self.value != 0:
            text = pygame.font.SysFont('Arial', 50).render(str(self.value), True, BLACK)
            text_rect = text.get_rect(center=self.tile_rect.center)
            window.blit(text, text_rect)

        # Draw the indicator if selected
        if self.selected:
            pygame.draw.rect(window, select_color, self.tile_rect, 3)

    def draw_solvestep(self, window, color=L_GREEN):
        """Draw function for the GUI solver"""

        pygame.draw.rect(window, WHITE, (self.x + 1, self.y + 1, self.gap, self.gap), 0)

        text = pygame.font.SysFont('Arial', 50).render(str(self.value), True, BLACK)
        text_rect = text.get_rect(center=self.tile_rect.center)
        window.blit(text, text_rect)
        pygame.draw.rect(window, color, (self.x + 1, self.y + 1, self.gap, self.gap), 3)
