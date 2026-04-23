import pygame
from src.config import SCREEN_WIDTH, SCREEN_HEIGHT, BLACK, WHITE
from src.scene import Scene


class TitleScene(Scene):
    def __init__(self, manager):
        self.manager = manager
        self.font_big = pygame.font.SysFont(None, 72)
        self.font_sm = pygame.font.SysFont(None, 28)
        self._load_high_score()

    def _load_high_score(self):
        import os
        self.high_score = 0
        path = os.path.expanduser("~/.void_score")
        try:
            with open(path) as f:
                self.high_score = int(f.read().strip())
        except (FileNotFoundError, ValueError):
            pass

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            from src.scenes.play import PlayScene
            self.manager.switch(PlayScene(self.manager))

    def draw(self, surface):
        surface.fill(BLACK)
        title = self.font_big.render("VOID", True, WHITE)
        surface.blit(title, (SCREEN_WIDTH // 2 - title.get_width() // 2,
                             SCREEN_HEIGHT // 3))
        prompt = self.font_sm.render("Press any key", True, WHITE)
        surface.blit(prompt, (SCREEN_WIDTH // 2 - prompt.get_width() // 2,
                              SCREEN_HEIGHT // 2 + 40))
        if self.high_score > 0:
            hs = self.font_sm.render(f"Best: {self.high_score}", True, WHITE)
            surface.blit(hs, (SCREEN_WIDTH // 2 - hs.get_width() // 2,
                              SCREEN_HEIGHT // 2 + 80))
