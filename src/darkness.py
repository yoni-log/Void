import math
import pygame
from src.config import (
    SCREEN_HEIGHT, BLACK,
    DARK_START_X, DARK_BASE_SPEED, DARK_SAMPLE_STEP,
)


class Darkness:
    def __init__(self):
        self.base_x = DARK_START_X
        self.time = 0.0

    def update(self, dt, player_x, player_dx=0.0):
        self.time += dt
        speed = DARK_BASE_SPEED
        base_move = speed * dt
        player_match = max(0.0, player_dx) * 0.8
        self.base_x += base_move + player_match

    def edge_x_at(self, y):
        t = self.time
        return (self.base_x
                + 30 * math.sin(y * 0.02 + t * 1.5)
                + 15 * math.sin(y * 0.05 + t * 3.0))

    def draw(self, surface, camera_x):
        points = []
        for sy in range(0, SCREEN_HEIGHT + DARK_SAMPLE_STEP, DARK_SAMPLE_STEP):
            y = min(sy, SCREEN_HEIGHT)
            points.append((self.edge_x_at(y) - camera_x, y))
        points.append((points[-1][0], SCREEN_HEIGHT))
        points.append((-10, SCREEN_HEIGHT))
        points.append((-10, 0))
        if len(points) >= 3:
            pygame.draw.polygon(surface, BLACK, points)
