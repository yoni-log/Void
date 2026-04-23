import os
import pygame
from src.config import SCREEN_WIDTH, SCREEN_HEIGHT, BLACK, WHITE, YELLOW
from src.scene import Scene


class GameOverScene(Scene):
    def __init__(self, manager, score, distance, coins):
        self.manager = manager
        self.score = score
        self.distance = distance
        self.coins = coins
        self.font_big = pygame.font.SysFont(None, 60)
        self.font_med = pygame.font.SysFont(None, 36)
        self.font_sm = pygame.font.SysFont(None, 28)
        self.new_best = False
        self._save_high_score()

    def _save_high_score(self):
        path = os.path.expanduser("~/.void_score")
        best = 0
        try:
            with open(path) as f:
                best = int(f.read().strip())
        except (FileNotFoundError, ValueError):
            pass
        if self.score > best:
            self.new_best = True
            with open(path, "w") as f:
                f.write(str(self.score))

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                from src.scenes.play import PlayScene
                self.manager.switch(PlayScene(self.manager))
            elif event.key == pygame.K_ESCAPE:
                from src.scenes.title import TitleScene
                self.manager.switch(TitleScene(self.manager))

    def draw(self, surface):
        surface.fill(BLACK)
        cy = SCREEN_HEIGHT // 4
        title = self.font_big.render("CONSUMED", True, WHITE)
        surface.blit(title, (SCREEN_WIDTH // 2 - title.get_width() // 2, cy))
        cy += 70
        for label, val in [("Distance", f"{self.distance}m"),
                           ("Coins", str(self.coins)),
                           ("Score", str(self.score))]:
            txt = self.font_med.render(f"{label}  {val}", True, WHITE)
            surface.blit(txt, (SCREEN_WIDTH // 2 - txt.get_width() // 2, cy))
            cy += 40
        if self.new_best:
            nb = self.font_med.render("New best!", True, YELLOW)
            surface.blit(nb, (SCREEN_WIDTH // 2 - nb.get_width() // 2, cy + 10))
            cy += 50
        cy += 30
        hint = self.font_sm.render("Enter: retry   Esc: title", True, WHITE)
        surface.blit(hint, (SCREEN_WIDTH // 2 - hint.get_width() // 2, cy))
