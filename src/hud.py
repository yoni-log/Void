import math
import pygame
from src.config import (
    SCREEN_WIDTH, BLACK, WHITE, GRAY,
    HUD_BAR_WIDTH, HUD_BAR_HEIGHT,
    SHIELD_DURATION, SPEED_DURATION,
)


class Hud:
    def __init__(self):
        self.font = pygame.font.SysFont(None, 26)

    def draw(self, surface, distance, coins, score, submersion, player, time):
        # left stats
        y = 12
        for text in [f"DIST  {distance:05d}m",
                     f"COINS {coins:03d}",
                     f"SCORE {score:05d}"]:
            txt = self.font.render(text, True, BLACK)
            surface.blit(txt, (12, y))
            y += 22

        # submersion bar - top right
        bx = SCREEN_WIDTH - HUD_BAR_WIDTH - 12
        by = 12
        pygame.draw.rect(surface, BLACK,
                         (bx - 1, by - 1, HUD_BAR_WIDTH + 2, HUD_BAR_HEIGHT + 2), 1)
        fill_w = int(HUD_BAR_WIDTH * submersion)
        if fill_w > 0:
            alpha = 255
            if submersion > 0.7:
                freq = 4.0 if submersion > 0.9 else 2.0
                alpha = int(155 + 100 * abs(math.sin(time * freq * math.pi)))
            bar = pygame.Surface((fill_w, HUD_BAR_HEIGHT), pygame.SRCALPHA)
            bar.fill((0, 0, 0, alpha))
            surface.blit(bar, (bx, by))

        # vignette when critical
        if submersion > 0.9:
            vig = pygame.Surface((surface.get_width(), surface.get_height()),
                                 pygame.SRCALPHA)
            a = int(60 * abs(math.sin(time * 4 * math.pi)))
            pygame.draw.rect(vig, (0, 0, 0, a),
                             (0, 0, surface.get_width(), surface.get_height()), 20)
            surface.blit(vig, (0, 0))

        # active powerup indicator - bottom right
        indicators = []
        if player.shield_timer > 0:
            indicators.append(("SH", player.shield_timer))
        if player.speed_timer > 0:
            indicators.append(("SP", player.speed_timer))
        iy = surface.get_height() - 30
        for label, remaining in indicators:
            txt = self.font.render(f"{label} {remaining:.1f}s", True, BLACK)
            surface.blit(txt, (SCREEN_WIDTH - txt.get_width() - 12, iy))
            iy -= 22
