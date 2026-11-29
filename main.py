import os
from pathlib import Path

import pygame as pg

from background import Background
from bots import Bots
from buttons import Buttons
from card_back import CardBack
from cards import Cards
from exit import Exit
from music_menu import MusicMenu
from sounds import Sounds


class Ochko:
    def __init__(self):
        os.chdir(Path(__file__).resolve().parent)
        pg.init()
        self.screen = pg.display.set_mode((0, 0), pg.FULLSCREEN)
        pg.display.set_caption("Ochko")
        pg.display.set_icon(pg.image.load("assets/ico/cards.ico"))
        self.clock = pg.time.Clock()
        self.card_back = CardBack(self)
        self.background = Background(self)
        self.sounds = Sounds(self)
        self.music = MusicMenu(self)
        self.exit = Exit(self)
        self.bots = Bots(self)
        self.buttons = Buttons(self)
        self.cards = Cards(self)
        self.hovered = None
        self.start_game()

    def start_game(self):
        self.bots.reset_game()
        self.cards.reset_game()

    def menu(self):
        if self.exit.check_exit:
            return "exit"
        if self.card_back.choice:
            return "back"
        if self.background.check:
            return "background"
        if self.music.open:
            return "music"
        return None

    def target(self, pos):
        menu = self.menu()
        if self.exit.button_rect.collidepoint(pos):
            return "exit"
        for key, rect in (("back", self.card_back.button_choice_rect),
                          ("background", self.background.button_rect),
                          ("music", self.music.button_rect)):
            if menu in (None, key) and rect.collidepoint(pos):
                return key
        if menu is None and self.cards.phase == "player":
            return self.buttons.at(pos)
        return None

    def _check_mouse_pos(self, pos=None):
        if pos is None:
            pos = pg.mouse.get_pos()
        hovered = self.target(pos)
        menu = self.menu()
        if hovered and hovered != self.hovered and hovered != menu:
            self.sounds.button_vizit.play()
        self.hovered = hovered
        for name, obj, attr, redraw in (
            ("background", self.background, "check_button", self.background.create_button),
            ("back", self.card_back, "mouse_button_choice_visit", self.card_back.create_button_choice),
            ("exit", self.exit, "check_button", self.exit.make_button),
        ):
            highlight = hovered == name or menu == name
            if highlight != getattr(obj, attr):
                setattr(obj, attr, highlight)
                redraw()
        if self.exit.check_exit:
            self.exit.check_mouse_pos(pos)
            self.sounds.yes_no_sounds(pos)

    def toggle_exit(self):
        if self.exit.check_exit:
            self.exit.check_exit = False
            for sound in (self.sounds.exit_sound, self.sounds.yes_sound, self.sounds.no_sound):
                sound.stop()
        else:
            self.sounds.sounds_exit()
            self.exit.check_exit = True
            self.sounds.exit_sound.play()
        self.exit.exit_close = int(self.exit.check_exit)

    def close_menu(self, menu):
        if menu == "exit":
            self.toggle_exit()
        elif menu == "music":
            self.music.open = False
        elif menu == "background":
            self.background.check = False
            self.background.check_close = 0
        elif menu == "back":
            self.card_back.choice = False
            self.card_back.choice_close = 0

    def click(self, pos):
        action = self.target(pos)
        menu = self.menu()
        if action == "exit":
            self.toggle_exit()
        elif action and action == menu:
            self.close_menu(menu)
        elif menu == "exit":
            if self.exit.no_rect.collidepoint(pos):
                self.toggle_exit()
            else:
                self.exit.check_mousedown(pos)
        elif menu == "background":
            self.background.check_mousedown(pos)
        elif menu == "back":
            self.card_back.check_mousedown(pos)
        elif menu == "music":
            self.music.select(pos)
        elif action == "music":
            self.music.open = True
        elif action == "background":
            self.background.check = True
        elif action == "back":
            self.card_back.choice = True
        elif action == "take":
            self.cards.take()
        elif action == "stop":
            self.cards.stand()
        self._check_mouse_pos(pos)

    def run_game(self):
        previous_frame = None
        while True:
            dt = self.clock.tick(60)
            refresh = False
            for event in pg.event.get():
                if event.type in (pg.WINDOWEXPOSED, pg.WINDOWRESTORED, pg.MOUSEBUTTONDOWN, pg.KEYDOWN):
                    refresh = True
                if event.type == pg.QUIT:
                    return
                if event.type == pg.KEYDOWN:
                    if event.key == pg.K_ESCAPE:
                        if self.menu():
                            self.close_menu(self.menu())
                        else:
                            self.toggle_exit()
                    elif event.key in (pg.K_KP_ENTER, pg.K_RETURN) and self.exit.check_exit:
                        return
                elif event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
                    self.click(event.pos)
            if not self.menu():
                self.cards.update(min(dt, 100))
            pos = pg.mouse.get_pos()
            frame = (self.cards.phase, self.cards.revealed, self.menu(), pos)
            moving = self.cards.phase in ("flight", "return") and not self.menu()
            if refresh or moving or frame != previous_frame:
                self._check_mouse_pos(pos)
                self.draw()
                previous_frame = frame

    def draw(self):
        self.background.draw_background()
        self.bots.draw_bots()
        self.card_back.draw_deck()
        self.cards.draw()
        self.card_back.draw_button_choice()
        self.background.draw_button()
        self.screen.blit(self.music.buttons[self.hovered == "music" or self.music.open],
                         self.music.button_rect)
        self.exit.draw_button()
        self.buttons.draw(self.hovered)
        if self.card_back.choice:
            self.card_back.draw_new_window()
        if self.background.check:
            self.background.draw_menu()
        if self.music.open:
            self.music.draw()
        if self.exit.check_exit:
            self.exit.draw_exit()
        pg.display.flip()


if __name__ == "__main__":
    try:
        Ochko().run_game()
    finally:
        pg.quit()
