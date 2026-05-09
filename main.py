import sys

import numpy as np
import pygame

from config import GAME_WIDTH, WINDOW_HEIGHT, WINDOW_WIDTH
from grid import Grid

g1 = Grid(6, 6)

g1.add_cell(1, 1, 3)

g1.add_cell(2, 1, 1)
g1.add_cell(2, 2, 1)
g1.add_cell(2, 3, 1)
g1.add_cell(2, 4, 1)

g1.add_cell(4, 4, 2)
g1.add_cell(3, 3, 2)
g1.add_cell(5, 2, 2)


def main():
    pygame.init()
    SCREEN = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    CLOCK = pygame.time.Clock()

    last_update = pygame.time.get_ticks()
    update_delay = 1000

    running = False

    cell_type = "wall"

    while True:
        current_time = pygame.time.get_ticks()

        g1.drawGrid(SCREEN)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_x, mouse_y = pygame.mouse.get_pos()
                block_size = (GAME_WIDTH) // g1.width

                grid_x = mouse_x // block_size
                grid_y = mouse_y // block_size

                if 0 <= grid_x < g1.width and 0 <= grid_y < g1.height:
                    if cell_type == "air":
                        g1.grid[grid_x][grid_y] = 0
                    elif cell_type == "wall":
                        g1.grid[grid_x][grid_y] = 1
                    elif cell_type == "agent":
                        g1.grid[grid_x][grid_y] = 2
                    else:
                        g1.grid[grid_x][grid_y] = 3

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    running = not running
                    status = "BĚŽÍ" if running else "PAUZA"
                    pygame.display.set_caption(f"{status}")

                if event.key == pygame.K_r:
                    g1.grid = np.zeros((g1.width, g1.height), dtype=int)

                if event.key == pygame.K_u:
                    cell_type = "air"
                elif event.key == pygame.K_i:
                    cell_type = "wall"
                elif event.key == pygame.K_o:
                    cell_type = "agent"
                elif event.key == pygame.K_p:
                    cell_type = "exit"

        if running and current_time - last_update > update_delay:
            g1.move(g1.BFS())

            last_update = current_time

        pygame.display.update()

        CLOCK.tick(60)


main()
