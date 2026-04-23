import sys
import pygame
from src.config import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, TITLE

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption(TITLE)
clock = pygame.time.Clock()

from src.scene import SceneManager
from src.scenes.title import TitleScene
from src import audio
audio.init()

manager = SceneManager()
manager.switch(TitleScene(manager))

while True:
    dt = clock.tick(FPS) / 1000.0
    dt = min(dt, 0.05)  # cap delta to avoid physics explosions

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        manager.handle_event(event)

    manager.update(dt)
    manager.draw(screen)
    pygame.display.flip()
