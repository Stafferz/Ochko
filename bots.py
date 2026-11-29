from pathlib import Path
import random

import pygame as pg


class Bots:
    def __init__(self, game):
        self.screen = game.screen
        self.portraits = list(Path("assets/bots").glob("*.png"))
        self.font = pg.font.Font("assets/font/regular.ttf", 48)

    def reset_game(self):
        self.images = []
        self.rects = []
        width, height = self.screen.get_size()
        for path, x in zip(random.sample(self.portraits, 2), (width // 3, int(width / 1.4))):
            portrait_height = min(280, height // 3)
            image = pg.transform.scale(pg.image.load(path), (portrait_height * 4 // 7, portrait_height))
            self.images.append(image)
            self.rects.append(image.get_rect(center=(x, height // 4)))

    def draw_bots(self):
        for image, rect in zip(self.images, self.rects):
            self.screen.blit(image, rect)

    @staticmethod
    def wants_card(hand, values):
        score = sum(values[card] for card in hand)
        unseen = [value for card, value in values.items() if card not in hand]
        safe = sum(score + value <= 21 for value in unseen) / len(unseen)
        # Чем выше счёт, тем меньше смысла рисковать даже при безопасных картах.
        chance = safe ** 2 * min(1, max(0, (21 - score) / 6))
        return random.random() < chance
