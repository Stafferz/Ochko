import pygame as pg
import sys
import settings

class Exit:
    """Класс для окна и звука выхода."""
    
    def __init__(self, game):
        self.game = game
        self.screen = game.screen
        self.screen_rect = self.screen.get_rect()
        self.font_button = pg.font.Font("assets/font/misterbrush.ttf", 20)
        self.font_menu = pg.font.Font("assets/font/shakyhands.otf", 70)
        self.font_buttons_menu = pg.font.Font("assets/font/shakyhands.otf", 60)
        self.check_exit = False
        self.check_button = False
        self.check_yes = False
        self.check_no = False
        self.exit_close = 0
        
        self.make_button()
        self.make_exit()
        self.make_yes_no()
        
    def make_yes_no(self):
        """Смена цветов для кнопок да/нет в меню выхода"""
        if not self.check_yes:
            self.img_yes = self.font_buttons_menu.render("Да", True,
                                                         settings.white)
        else:
            self.img_yes = self.font_buttons_menu.render("Да", True,
                                                         settings.white,
                                                         settings.red)
        if not self.check_no:
            self.img_no = self.font_buttons_menu.render("Нет", True,
                                                        settings.white)
        else:
            self.img_no = self.font_buttons_menu.render("Нет", True,
                                                        settings.white,
                                                        settings.lime)
        self.no_rect = self.img_no.get_rect()
        self.yes_rect = self.img_yes.get_rect()
        self.yes_rect.x = self.overlay.left + 100
        self.yes_rect.bottom = self.overlay.bottom - 100
        self.no_rect.right = self.overlay.right - 100
        self.no_rect.bottom = self.overlay.bottom - 100
        
    def make_exit(self):
        """Создаёт меню выхода."""
        message = "Ты точно хочешь выйти?"
        self.overlay = pg.Rect(0, 0, 800, 600)
        self.back_overlay = pg.Rect(0, 0, 804, 604)
        self.overlay.center = self.screen_rect.center
        self.back_overlay.center = self.overlay.center
        self.img_message = self.font_menu.render(message, True, settings.yellow)
        self.message_rect = self.img_message.get_rect()
        self.message_rect.centerx = self.overlay.centerx
        self.message_rect.y = self.overlay.top + 70
        
    def draw_exit(self):
        """Выводит меню выхода"""
        pg.draw.rect(self.screen, settings.yellow, self.back_overlay)
        pg.draw.rect(self.screen, settings.blue, self.overlay)
        self.screen.blit(self.img_no, self.no_rect)
        self.screen.blit(self.img_yes, self.yes_rect)
        self.screen.blit(self.img_message, self.message_rect)
        
    def make_button(self):
        """Создаёт кнопку "выйти" на экране"""
        message = "Выйти"
        if not self.check_button:
            self.img_button = self.font_button.render(message, True, 
                                                      settings.white,
                                                      settings.blue)
        else:
            self.img_button = self.font_button.render(message, True, 
                                                      settings.black,
                                                      settings.yellow)
        self.button_rect = self.img_button.get_rect()
        self.button_rect.midleft = self.game.music.button_rect.midright
        self.button_rect.x += 20
        
    def draw_button(self):
        """Рисует кнопку "выйти" на экране"""
        self.screen.blit(self.img_button, self.button_rect)
        
    def check_mousedown(self, mouse_pos):
        """Проверяет нажатия кнопок в меню выхода"""
        if self.no_rect.collidepoint(mouse_pos):
            self.game.sounds.no_sound.stop()
            self.exit_close = 0
            self.check_exit = False
            self.game._check_mouse_pos()
        elif self.yes_rect.collidepoint(mouse_pos):
            sys.exit()
        elif self.exit_close == 2:
            self.exit_close = 0
            self.game.sounds.exit_sound.stop()
            self.check_exit = False
            self.game.sounds.button_vizit_check = True
            
    def check_mouse_pos(self, mouse_pos):
        """Меняет цвет кнопок в меню выхода"""
        if self.yes_rect.collidepoint(mouse_pos):
            self.check_yes = True
            self.make_yes_no()
        else:
            self.check_yes = False
            self.make_yes_no()
            
        if self.no_rect.collidepoint(mouse_pos):
            self.check_no = True
            self.make_yes_no()
        else:
            self.check_no = False
            self.make_yes_no()

