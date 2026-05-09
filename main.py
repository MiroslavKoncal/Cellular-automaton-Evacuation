import sys

import numpy as np
import pygame

from config import BLACK, GAME_WIDTH, UPDATE_DELAY, WHITE, WINDOW_HEIGHT, WINDOW_WIDTH
from grid import Grid

g1 = Grid(12, 12)


def main():
    pygame.init()
    SCREEN = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    CLOCK = pygame.time.Clock()

    last_update = pygame.time.get_ticks()

    running = False

    cell_type = "wall"

    font = pygame.font.SysFont("Helvetica", 30)
    pygame.font.init()

    while True:
        SCREEN.fill(BLACK)

        t1 = font.render("U = Air", False, WHITE)
        SCREEN.blit(t1, (800, 0))

        t2 = font.render("I = Wall", False, WHITE)
        SCREEN.blit(t2, (800, 50))

        t3 = font.render("O = Agent", False, WHITE)
        SCREEN.blit(t3, (800, 100))

        t4 = font.render("P = Exit", False, WHITE)
        SCREEN.blit(t4, (800, 150))

        t5 = font.render("Space = Run/Stop", False, WHITE)
        SCREEN.blit(t5, (800, 200))

        t6 = font.render("R = Clear", False, WHITE)
        SCREEN.blit(t6, (800, 250))

        t7 = font.render(f"Current: {cell_type}", False, WHITE)
        SCREEN.blit(t7, (800, 750))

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
                    status = "Running" if running else "Pause"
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

        if running and current_time - last_update > UPDATE_DELAY:
            g1.move(g1.BFS())

            last_update = current_time

        pygame.display.update()

        CLOCK.tick(60)


main()
