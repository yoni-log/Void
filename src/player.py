import math
import pygame
from src.config import (
    PLAYER_SIZE, PLAYER_ACCEL, PLAYER_MAX_SPEED, PLAYER_FRICTION,
    PLAYER_OUTLINE_MIN, PLAYER_OUTLINE_MAX,
    GROUND_HEIGHT, SCREEN_HEIGHT, BLACK, WHITE,
    SUBMERSION_RISE_RATE, SUBMERSION_FALL_RATE, SUBMERSION_SLOW_MAX,
    SPEED_MULTIPLIER,
)

HALF = PLAYER_SIZE / 2


def _rot_sq(cx, cy, half, angle):
    c, s = math.cos(angle), math.sin(angle)
    return [(cx + x * c - y * s, cy + x * s + y * c)
            for x, y in [(-half, -half), (half, -half), (half, half), (-half, half)]]


class Player:
    def __init__(self, x, y):
        self.x, self.y = x, y
        self.vx, self.vy = 0.0, 0.0
        self.angle = 0.0
        self.submersion = 0.0
        self.alive = True
        self.shield_timer = 0.0
        self.speed_timer = 0.0

    @property
    def rect(self):
        return pygame.Rect(self.x, self.y, PLAYER_SIZE, PLAYER_SIZE)

    def update(self, dt, obstacles, darkness_edge_func):
        keys = pygame.key.get_pressed()
        mx = (keys[pygame.K_RIGHT] or keys[pygame.K_d]) - (keys[pygame.K_LEFT] or keys[pygame.K_a])
        my = (keys[pygame.K_DOWN] or keys[pygame.K_s]) - (keys[pygame.K_UP] or keys[pygame.K_w])

        speed_mult = 1.0
        if self.speed_timer > 0:
            speed_mult = SPEED_MULTIPLIER
        if self.submersion > 0:
            speed_mult *= (1.0 - SUBMERSION_SLOW_MAX * self.submersion)
        max_spd = PLAYER_MAX_SPEED * speed_mult

        for attr, move in [("vx", mx), ("vy", my)]:
            v = getattr(self, attr)
            if move:
                v += move * PLAYER_ACCEL * dt
                v = max(-max_spd, min(max_spd, v))
            else:
                f = PLAYER_FRICTION * dt
                v = 0 if abs(v) <= f else v - f if v > 0 else v + f
            setattr(self, attr, v)

        self.x += self.vx * dt
        self.y += self.vy * dt
        self._push_out(obstacles)

        if self.y < 0:
            self.y, self.vy = 0, 0
        ground_y = SCREEN_HEIGHT - GROUND_HEIGHT - PLAYER_SIZE
        if self.y > ground_y:
            self.y, self.vy = ground_y, 0

        speed = math.hypot(self.vx, self.vy)
        if speed > 15:
            target = math.atan2(self.vy, self.vx)
            diff = (target - self.angle + math.pi) % (2 * math.pi) - math.pi
            self.angle += diff * min(1.0, 10 * dt)

        cx, cy = self.x + HALF, self.y + HALF
        if darkness_edge_func:
            if cx < darkness_edge_func(cy):
                if self.shield_timer > 0:
                    self.shield_timer = 0
                else:
                    self.submersion += SUBMERSION_RISE_RATE * dt
            else:
                self.submersion -= SUBMERSION_FALL_RATE * dt
            self.submersion = max(0.0, min(1.0, self.submersion))
            if self.submersion >= 1.0:
                self.alive = False

        self.shield_timer = max(0, self.shield_timer - dt)
        self.speed_timer = max(0, self.speed_timer - dt)

    def _push_out(self, obstacles):
        cx, cy = self.x + HALF, self.y + HALF
        for obs in obstacles:
            dx, dy = cx - obs["cx"], cy - obs["cy"]
            dist = math.hypot(dx, dy)
            min_dist = HALF + obs["radius"]
            if 0 < dist < min_dist:
                nx, ny = dx / dist, dy / dist
                push = min_dist - dist
                self.x += nx * push
                self.y += ny * push

    def draw(self, surface, camera_x):
        scx, scy = self.x + HALF - camera_x, self.y + HALF
        outline = int(PLAYER_OUTLINE_MIN +
                       (PLAYER_OUTLINE_MAX - PLAYER_OUTLINE_MIN) * self.submersion)
        if outline > 0:
            pygame.draw.polygon(surface, BLACK, _rot_sq(scx, scy, HALF + outline, self.angle))
        pygame.draw.polygon(surface, WHITE, _rot_sq(scx, scy, HALF, self.angle))
