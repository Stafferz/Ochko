import pygame as pg
import settings

class Background:
    """Класс для выбора фона."""
    
    def __init__(self, game):
        self.game = game
        self.screen = game.screen
        self.screen_rect = self.screen.get_rect()
        
        self.background_img_1 = pg.image.load("assets/background/1.jpg")
        self.background_img_1 = pg.transform.scale(self.background_img_1, self.screen.get_size())
        self.background_img_1_rect = self.background_img_1.get_rect()
        self.background_img_2 = pg.image.load("assets/background/2.jpg")
        self.background_img_2 = pg.transform.scale(self.background_img_2, self.screen.get_size())
        self.background_img_2_rect = self.background_img_2.get_rect()
        self.background_img_3 = pg.image.load("assets/background/3.jpg")
        self.background_img_3 = pg.transform.scale(self.background_img_3, self.screen.get_size())
        self.background_img_3_rect = self.background_img_3.get_rect()
        self.pre_img_1 = pg.image.load("assets/background/pre_1.jpg")
        self.pre_img_2 = pg.image.load("assets/background/pre_2.jpg")
        self.pre_img_3 = pg.image.load("assets/background/pre_3.jpg")
        self.pre_img_1_rect = self.pre_img_1.get_rect()
        self.pre_img_2_rect = self.pre_img_2.get_rect()
        self.pre_img_3_rect = self.pre_img_3.get_rect()
        self.font_button = pg.font.Font("assets/font/misterbrush.ttf", 20)
        self.font_menu = pg.font.Font("assets/font/misterbrush.ttf", 30)
        
        self.number_background = 0
        self.check_close = 0
        self.check = False
        self.check_button = False
        self.create_button()
        self.make_menu()
        
    def create_button(self):
        """Создаёт кнопку выбора фона"""
        message = "Изменить фон"
        if not self.check_button:
            self.img_button = self.font_button.render(message, True, 
                                                      settings.white, 
                                                      settings.blue)
        else:
            self.img_button = self.font_button.render(message, True, 
                                                      settings.black, 
                                                      settings.yellow)
        self.button_rect = self.img_button.get_rect()
        self.button_rect.midleft = self.game.card_back.button_choice_rect.midright
        self.button_rect.x += 20
        
    def draw_button(self):
        """Рисует кнопку выбора фона"""
        self.screen.blit(self.img_button, self.button_rect)
        
    def make_menu(self):
        """Создаёт меню выбора фона"""
        self.overlay = pg.Rect(0, 0, 800, 600)
        self.back_overlay = pg.Rect(0, 0, 804, 604)
        self.pre_img_0 = pg.Rect(0, 0, 375, 210)
        self.overlay.center = self.screen_rect.center
        self.back_overlay.center = self.overlay.center
        self.pre_img_1_rect.y = self.overlay.top + 70
        self.pre_img_1_rect.right = self.overlay.right - 10
        self.pre_img_2_rect.bottom = self.overlay.bottom - 60
        self.pre_img_2_rect.left = self.overlay.left + 10
        self.pre_img_3_rect.x = self.pre_img_1_rect.x
        self.pre_img_3_rect.bottom = self.overlay.bottom - 60
        self.pre_img_0.x = self.pre_img_2_rect.x
        self.pre_img_0.y = self.pre_img_1_rect.y
        self.img_font = self.font_menu.render("Выберите фон:", True,
                                              settings.black)
        self.img_font_rect = self.img_font.get_rect()
        self.img_font_rect.y = self.overlay.top + 10
        self.img_font_rect.centerx = self.overlay.centerx
        
    def draw_menu(self):
        """Рисует меню выбора фона"""
        pg.draw.rect(self.screen, settings.black, self.back_overlay)
        pg.draw.rect(self.screen, settings.yellow, self.overlay)
        self.screen.blit(self.pre_img_1, self.pre_img_1_rect)
        self.screen.blit(self.pre_img_2, self.pre_img_2_rect)
        self.screen.blit(self.pre_img_3, self.pre_img_3_rect)
        pg.draw.rect(self.screen, settings.default_background, self.pre_img_0)
        self.screen.blit(self.img_font, self.img_font_rect)
        
    def check_mousedown(self, mouse_pos):
        """Проверка куда нажала мышь в меню выбора фона"""
        if self.pre_img_0.collidepoint(mouse_pos) and not (
            self.game.exit.check_exit
        ):
            self.number_background = 0
            self.check = False
            self.game._check_mouse_pos()
            self.check_close = 0
        elif self.pre_img_1_rect.collidepoint(mouse_pos) and not (
            self.game.exit.check_exit
        ):
            self.number_background = 1
            self.check = False
            self.game._check_mouse_pos()
            self.check_close = 0
        elif self.pre_img_2_rect.collidepoint(mouse_pos) and not (
            self.game.exit.check_exit
        ):
            self.number_background = 2
            self.check = False
            self.game._check_mouse_pos()
            self.check_close = 0
        elif self.pre_img_3_rect.collidepoint(mouse_pos) and not (
            self.game.exit.check_exit
        ):
            self.number_background = 3
            self.check = False
            self.game._check_mouse_pos()
            self.check_close = 0
        if self.check_close == 2:
            self.check = False
            self.check_close = 0
            self.game.sounds.button_vizit_check = True
            
    def draw_background(self):
        """Отрисовка фона."""
        if self.number_background == 0:
            self.screen.fill(settings.default_background)
        elif self.number_background == 1:
            self.screen.blit(self.background_img_1, self.background_img_1_rect)
        elif self.number_background == 2:
            self.screen.blit(self.background_img_2, self.background_img_2_rect)
        elif self.number_background == 3:
            self.screen.blit(self.background_img_3, self.background_img_3_rect)
