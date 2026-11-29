from pathlib import Path
import pygame as pg
import random

class Sounds:
    """Класс для всех звуков игры."""
    
    def __init__(self, game):
        self.game = game
        self.button_vizit = pg.mixer.Sound("assets/music/visit_button.ogg")
        self.button_vizit_check = False
        self.sounds = ["cars", "lyn"]
        self.no_vizit = False
        self.yes_vizit = False
        self.take_card = pg.mixer.Sound("assets/music/take_card.ogg")
        
        self.shuffle = pg.mixer.Sound("assets/music/shuffle.ogg")
        self.round_channel = pg.mixer.Channel(0)
        pg.mixer.set_reserved(1)
        self.win_dir = Path("assets/music_win")
        self.bot_sounds = sorted(self.win_dir.glob("*.ogg"))
        self.restore_music()

    def restore_music(self):
        self.music_volume = 0.14
        pg.mixer.music.set_volume(self.music_volume)

    def play_win(self, player):
        path = self.win_dir / "1.mp3" if player else random.choice(self.bot_sounds)
        self.music_volume = 0.035
        pg.mixer.music.set_volume(self.music_volume)
        self.round_channel.play(pg.mixer.Sound(path))

    def sounds_exit(self):
        """Рандомизирует набор звуков и фиксит да/нет при запуске меню."""
        check = random.choice(self.sounds)
        if check == "cars":
            self.no_sound = pg.mixer.Sound("assets/music/exit_no cars.ogg")
            self.yes_sound = pg.mixer.Sound("assets/music/exit_yes cars.ogg")
            self.exit_sound = pg.mixer.Sound("assets/music/exit cars.ogg")
        elif check == "lyn":
            self.no_sound = pg.mixer.Sound("assets/music/exit_no lyn.ogg")
            self.yes_sound = pg.mixer.Sound("assets/music/exit_yes lyn.ogg")
            self.exit_sound = pg.mixer.Sound("assets/music/exit lyn.ogg")
        if not self.game.exit.check_exit:
            self.no_vizit = False
            self.yes_vizit = False
            
    def yes_no_sounds(self, mouse_pos):
        """Применяет звуки да/нет для меню выхода когда они нужны."""
        # Для "да"
        if self.game.exit.yes_rect.collidepoint(mouse_pos):
            if not self.yes_vizit:
                self.exit_sound.stop()
                self.yes_sound.play()
            self.yes_vizit = True
        else:
            self.yes_vizit = False
            self.yes_sound.stop()
        # Для "нет"
        if self.game.exit.no_rect.collidepoint(mouse_pos):
            if not self.no_vizit:
                self.exit_sound.stop()
                self.no_sound.play()
            self.no_vizit = True
        else:
            self.no_vizit = False
            self.no_sound.stop()

