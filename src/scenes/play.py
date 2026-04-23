import pygame
from src.config import (
    SCREEN_WIDTH, SCREEN_HEIGHT, GROUND_HEIGHT,
    WHITE, BLACK, YELLOW, CAMERA_LEAD, CAMERA_MIN_LEFT_MARGIN,
    PLAYER_SIZE, COIN_SIZE, POWERUP_SIZE,
    PARTICLE_COIN_COUNT, PARTICLE_POWERUP_COUNT,
    COIN_SCORE_VALUE, DISTANCE_SCORE_FACTOR,
)
from src.scene import Scene
from src.player import Player
from src.world import World
from src.darkness import Darkness
from src.hud import Hud
from src.particles import update_particles, draw_particles, spawn_burst
from src import audio


class PlayScene(Scene):
    def __init__(self, manager):
        self.manager = manager
        mid_y = (SCREEN_HEIGHT - GROUND_HEIGHT) // 2
        self.player = Player(200, mid_y)
        self.world = World()
        self.darkness = Darkness()
        self.hud = Hud()
        self.camera_x = 0.0
        self.particles = []
        self.distance = 0.0
        self.coins = 0
        self.time = 0.0

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            from src.scenes.title import TitleScene
            self.manager.switch(TitleScene(self.manager))

    def update(self, dt):
        self.time += dt
        player_dx = self.player.vx * dt
        self.darkness.update(dt, self.player.x, player_dx=player_dx)
        self.player.update(dt, self.world.get_obstacles(),
                           self.darkness.edge_x_at)

        target_cx = self.player.x - SCREEN_WIDTH * CAMERA_LEAD
        self.camera_x += (target_cx - self.camera_x) * 0.1
        min_x = self.camera_x + CAMERA_MIN_LEFT_MARGIN
        if self.player.x < min_x:
            self.player.x = min_x
            if self.player.vx < 0:
                self.player.vx = 0

        self.world.update(self.camera_x, dt)
        self.distance = max(self.distance, self.player.x / 100.0)

        # coin pickup
        pr = self.player.rect
        for coin in self.world.get_coin_data():
            crect = pygame.Rect(coin["x"], coin["y"], COIN_SIZE, COIN_SIZE)
            if pr.colliderect(crect):
                coin["alive"] = False
                self.coins += 1
                audio.play("coin")
                spawn_burst(self.particles, coin["x"], coin["y"],
                            PARTICLE_COIN_COUNT, YELLOW)

        # powerup pickup
        for pu in self.world.get_powerup_data():
            prect = pygame.Rect(pu["x"], pu["y"], POWERUP_SIZE, POWERUP_SIZE)
            if pr.colliderect(prect):
                pu["alive"] = False
                self._apply_powerup(pu["type"])
                audio.play("powerup")
                spawn_burst(self.particles, pu["x"], pu["y"],
                            PARTICLE_POWERUP_COUNT, WHITE)

        self.world.cleanup_dead()
        update_particles(self.particles, dt)

        if not self.player.alive:
            audio.play("death")
            from src.scenes.game_over import GameOverScene
            score = int(self.distance * DISTANCE_SCORE_FACTOR +
                        self.coins * COIN_SCORE_VALUE)
            self.manager.switch(GameOverScene(
                self.manager, score, int(self.distance), self.coins))

    def _apply_powerup(self, ptype):
        from src.config import SHIELD_DURATION, SPEED_DURATION
        if ptype == "shield":
            self.player.shield_timer = SHIELD_DURATION
        elif ptype == "speed":
            self.player.speed_timer = SPEED_DURATION

    def draw(self, surface):
        surface.fill(WHITE)
        pygame.draw.rect(surface, BLACK,
                         (0, SCREEN_HEIGHT - GROUND_HEIGHT, SCREEN_WIDTH, GROUND_HEIGHT))
        self.world.draw(surface, self.camera_x)
        self.player.draw(surface, self.camera_x)
        self.darkness.draw(surface, self.camera_x)
        draw_particles(surface, self.particles, self.camera_x)

        score = int(self.distance * DISTANCE_SCORE_FACTOR +
                    self.coins * COIN_SCORE_VALUE)
        self.hud.draw(surface, int(self.distance), self.coins, score,
                      self.player.submersion, self.player, self.time)
