import math
import random
import pygame
from src.config import (
    SCREEN_WIDTH, SCREEN_HEIGHT, GROUND_HEIGHT,
    CHUNK_WIDTH, SPAWN_AHEAD, DESPAWN_BEHIND,
    BLACK, YELLOW, COIN_SIZE, POWERUP_SIZE,
)
from src.chunks import pick_chunk_for_distance

PLAYFIELD_TOP = 30
PLAYFIELD_BOT = SCREEN_HEIGHT - GROUND_HEIGHT - 30


class World:
    def __init__(self):
        self.chunks = []
        self.next_x = 0.0
        self.total_distance = 0.0
        self.time = 0.0

    def update(self, camera_x, dt=0.016):
        self.total_distance = camera_x
        self.time += dt
        while self.next_x < camera_x + SCREEN_WIDTH + SPAWN_AHEAD:
            self._spawn_chunk()
        self.chunks = [c for c in self.chunks
                       if c["world_x"] + CHUNK_WIDTH > camera_x - DESPAWN_BEHIND]
        for c in self.chunks:
            for pickup in c["coins"] + c["powerups"]:
                if pickup["alive"]:
                    pickup["y"] = (pickup["base_y"]
                                   + math.sin(self.time * 2.0 + pickup["phase"]) * 25)

    def _spawn_chunk(self):
        chunk_def = pick_chunk_for_distance(self.total_distance)
        world_x = self.next_x

        obstacles = []
        for ox, radius in chunk_def["obstacles"]:
            obstacles.append({
                "cx": world_x + ox,
                "cy": random.uniform(PLAYFIELD_TOP + radius, PLAYFIELD_BOT - radius),
                "radius": radius,
            })

        coins = []
        for cx_off, _ in chunk_def["coins"]:
            coins.append({
                "x": world_x + cx_off,
                "base_y": random.uniform(PLAYFIELD_TOP + COIN_SIZE,
                                         PLAYFIELD_BOT - COIN_SIZE),
                "y": 0, "phase": random.uniform(0, 6.283),
                "size": COIN_SIZE, "alive": True,
            })

        powerups = []
        for px_off, _, ptype in chunk_def["powerups"]:
            powerups.append({
                "x": world_x + px_off,
                "base_y": random.uniform(PLAYFIELD_TOP + POWERUP_SIZE,
                                         PLAYFIELD_BOT - POWERUP_SIZE),
                "y": 0, "phase": random.uniform(0, 6.283),
                "size": POWERUP_SIZE, "alive": True, "type": ptype,
            })

        self.chunks.append({
            "world_x": world_x,
            "obstacles": obstacles, "coins": coins, "powerups": powerups,
        })
        self.next_x += CHUNK_WIDTH

    def get_obstacles(self):
        result = []
        for c in self.chunks:
            result.extend(c["obstacles"])
        return result

    def get_coin_data(self):
        return [coin for c in self.chunks for coin in c["coins"] if coin["alive"]]

    def get_powerup_data(self):
        return [pu for c in self.chunks for pu in c["powerups"] if pu["alive"]]

    def cleanup_dead(self):
        for c in self.chunks:
            c["coins"] = [x for x in c["coins"] if x["alive"]]
            c["powerups"] = [x for x in c["powerups"] if x["alive"]]

    def draw(self, surface, camera_x):
        for c in self.chunks:
            for obs in c["obstacles"]:
                sx = int(obs["cx"] - camera_x)
                sy = int(obs["cy"])
                r = obs["radius"]
                if -r < sx < SCREEN_WIDTH + r:
                    pygame.draw.circle(surface, BLACK, (sx, sy), r)

            for coin in c["coins"]:
                if coin["alive"]:
                    sx = coin["x"] - camera_x
                    if -20 < sx < SCREEN_WIDTH + 20:
                        pygame.draw.rect(surface, YELLOW,
                                         (sx, coin["y"], COIN_SIZE, COIN_SIZE))

            for pu in c["powerups"]:
                if pu["alive"]:
                    sx = pu["x"] - camera_x
                    if -20 < sx < SCREEN_WIDTH + 20:
                        hue = (pygame.time.get_ticks() / 1000.0) % 1.0
                        color = pygame.Color(0)
                        color.hsva = (hue * 360, 100, 100, 100)
                        pygame.draw.rect(surface, color,
                                         (sx, pu["y"], POWERUP_SIZE, POWERUP_SIZE))
