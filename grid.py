from collections import deque

import numpy as np
import pygame

from config import BLACK, BLUE, GAME_WIDTH, GREEN, WHITE, WINDOW_WIDTH


class Grid:
    def __init__(self, height, width):
        self.height = height
        self.width = width
        self.grid = np.zeros((width, height), dtype=int)

    def add_cell(self, x, y, type: int):
        if type in [0, 1, 2, 3]:
            self.grid[x][y] = type

    def move(self, value_grid):
        rows, cols = np.where(self.grid == 2)
        agents = list(zip(rows, cols))

        dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        new_positions = []

        for ax, ay in agents:
            current_dist = value_grid[ax][ay]
            if current_dist <= 0:
                continue

            best_move = (ax, ay)
            min_dist = current_dist

            for dx, dy in dirs:
                nx, ny = ax + dx, ay + dy

                if 0 <= nx < self.width and 0 <= ny < self.height:
                    if 0 <= value_grid[nx][ny] < min_dist:
                        min_dist = value_grid[nx][ny]
                        best_move = (nx, ny)

            if min_dist > 0:
                new_positions.append(best_move)
            else:
                pass

        self.grid[self.grid == 2] = 0

        for nx, ny in new_positions:
            if self.grid[nx][ny] != 3:
                self.grid[nx][ny] = 2

    def BFS(self):
        dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        value_grid = np.full((self.width, self.height), -1, dtype=int)

        res_x, res_y = np.where(self.grid == 3)
        if len(res_x) == 0:
            return value_grid

        queue = deque()
        for gx, gy in zip(res_x, res_y):
            value_grid[gx][gy] = 0
            queue.append((gx, gy))

        while queue:
            cx, cy = queue.popleft()

            for dx, dy in dirs:
                nx, ny = cx + dx, cy + dy

                if 0 <= nx < self.width and 0 <= ny < self.height:
                    if self.grid[nx][ny] != 1 and value_grid[nx][ny] == -1:
                        value_grid[nx][ny] = value_grid[cx][cy] + 1
                        queue.append((nx, ny))

        return value_grid

    def drawGrid(self, screen):
        blockSize = (GAME_WIDTH) // self.width
        if blockSize < 1:
            blockSize = 1
        for x in range(self.width):
            for y in range(self.height):
                rect = pygame.Rect(x * blockSize, y * blockSize, blockSize, blockSize)
                if self.grid[x][y] == 1:
                    pygame.draw.rect(screen, WHITE, rect)
                elif self.grid[x][y] == 2:
                    pygame.draw.rect(screen, BLUE, rect)
                elif self.grid[x][y] == 3:
                    pygame.draw.rect(screen, GREEN, rect)
                else:
                    pygame.draw.rect(screen, BLACK, rect)
                pygame.draw.rect(screen, (50, 50, 50), rect, 1)

    def __str__(self) -> str:
        result = ""
        for x in range(self.width):
            for y in range(self.height):
                match self.grid[x][y]:
                    case 0:
                        result += "·"
                    case 1:
                        result += "#"
                    case 2:
                        result += "O"
                    case 3:
                        result += "E"
            result += "\n"
        return result
