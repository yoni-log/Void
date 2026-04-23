import pygame


class Scene:
    def handle_event(self, event):
        pass

    def update(self, dt):
        pass

    def draw(self, surface):
        pass


class SceneManager:
    def __init__(self):
        self.scene = None

    def switch(self, scene):
        self.scene = scene

    def handle_event(self, event):
        if self.scene:
            self.scene.handle_event(event)

    def update(self, dt):
        if self.scene:
            self.scene.update(dt)

    def draw(self, surface):
        if self.scene:
            self.scene.draw(surface)
