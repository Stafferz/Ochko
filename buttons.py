import pygame as pg
import settings


class Buttons:
    def __init__(self, game):
        self.screen = game.screen
        font = pg.font.Font("assets/font/regular.ttf", 60)
        self.items = {}
        bottom = self.screen.get_height() - 10
        for action, name in (("stop", "Хватит"), ("take", "Взять")):
            normal = font.render(name, True, settings.white, settings.blue)
            hover = font.render(name, True, settings.black, settings.yellow)
            if action == "stop":
                normal, hover = hover, normal
            rect = normal.get_rect(bottomleft=(15, bottom))
            self.items[action] = normal, hover, rect
            bottom = rect.top - 10

    def at(self, pos):
        return next((action for action, (_, _, rect) in self.items.items()
                     if rect.collidepoint(pos)), None)

    def draw(self, hovered):
        for action, (normal, hover, rect) in self.items.items():
            self.screen.blit(hover if action == hovered else normal, rect)

