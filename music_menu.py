from pathlib import Path
import pygame as pg
import settings


class MusicMenu:
    def __init__(self, game):
        self.screen = game.screen
        self.game_sounds = game.sounds
        self.open = False
        self.selected = "no"
        self.panel = game.background.overlay.copy()
        font = game.background.font_button
        self.buttons = [font.render("Изменить музыку", True, fg, bg) for fg, bg in
                        ((settings.white, settings.blue), (settings.black, settings.yellow))]
        self.button_rect = self.buttons[0].get_rect(midleft=game.background.button_rect.midright)
        self.button_rect.x += 20
        font = game.background.font_menu
        self.title = font.render("Выберите музыку:", True, settings.black)
        self.options = []
        albums = [("barnyard", "Казино"), ("pomidory", "Помидоры"), ("svin", "Свин"),
                  ("bumer", "Свобода"), ("no", "Без музыки")]
        for i, (key, name) in enumerate(albums):
            image = pg.image.load(Path("assets/pics_music") / (key + ".png")).convert_alpha()
            frame = pg.Rect(0, 0, 220, 154)
            # Вписываем обложку с сохранением пропорций и обрезаем до общего формата.
            scale = max(frame.width / image.get_width(), frame.height / image.get_height())
            image = pg.transform.smoothscale(image, (round(image.get_width() * scale),
                                                     round(image.get_height() * scale)))
            frame.center = image.get_rect().center
            image = image.subsurface(frame).copy()
            x = self.panel.centerx + ((i % 3 - 1) * 250 if i < 3 else (i - 3.5) * 250)
            rect = image.get_rect(midtop=(x, self.panel.top + 85 + (i // 3) * 245))
            label = font.render(name, True, settings.black)
            caption = label.get_rect(midtop=(x, rect.bottom + 5))
            self.options.append((key, image, rect, label, caption))

    def draw(self):
        pg.draw.rect(self.screen, settings.black, self.panel.inflate(4, 4))
        pg.draw.rect(self.screen, settings.yellow, self.panel)
        self.screen.blit(self.title, self.title.get_rect(midtop=(self.panel.centerx, self.panel.top + 10)))
        for key, image, rect, label, caption in self.options:
            if key == self.selected:
                pg.draw.rect(self.screen, settings.black, rect.inflate(6, 6))
            self.screen.blit(image, rect)
            self.screen.blit(label, caption)

    def select(self, pos):
        for key, _, rect, _, caption in self.options:
            if rect.union(caption).collidepoint(pos):
                if key == "no":
                    pg.mixer.music.stop()
                elif key != self.selected:
                    pg.mixer.music.load(f"assets/music_fon/{key}.mp3")
                    pg.mixer.music.set_volume(self.game_sounds.music_volume)
                    pg.mixer.music.play(-1)
                self.selected = key
                self.open = False
                break
