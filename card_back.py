import pygame as pg
import settings

class CardBack(pg.sprite.Sprite):
    """Класс для движения, выбора и хранения рубашек карт."""
    
    def __init__(self, game):
        """Инициализирует все рубашки карт и позицию колоды."""
        super().__init__()
        self.game = game
        self.screen = game.screen
        self.screen_rect = self.screen.get_rect()
        self.font_for_choice = pg.font.Font("assets/font/misterbrush.ttf", 20)
        self.font_for_choice_window = pg.font.Font("assets/font/misterbrush.ttf", 30)
        self.mouse_button_choice_visit = False
        self.choice = False
        self.choice_close = 0
        self.cards_back = ["assets/card back/1.png", "assets/card back/2.png",
                      "assets/card back/3.png", "assets/card back/4.png",
                      "assets/card back/5.png", "assets/card back/6.png",
                      "assets/card back/7.png", "assets/card back/8.png"]
        self.card_back = pg.image.load(self.cards_back[0])
        self.make_deck()
        self.create_button_choice()
        self.new_window_deck()
        
    def make_deck(self):
        """Создание позиции колоды."""
        self.deck_rect = self.card_back.get_rect()
        self.deck_rect.midleft = self.screen_rect.midleft
        self.deck_rect.x = 30
        
    def draw_deck(self):
        """Отрисовка колоды."""
        self.screen.blit(self.card_back, self.deck_rect)
        
    def create_button_choice(self):
        """Создание кнопки для выбора колоды."""
        message = "Изменить рубашку"
        if not self.mouse_button_choice_visit:
            self.button_choice = self.font_for_choice.render(message, True, 
                                                             settings.white, 
                                                             settings.blue)
        else:
            self.button_choice = self.font_for_choice.render(message, True, 
                                                             settings.black, 
                                                             settings.yellow)
        self.button_choice_rect = self.button_choice.get_rect()
        self.button_choice_rect.x, self.button_choice_rect.y = 20, 10
        
    def draw_button_choice(self):
        """Рисует кнопку выбора"""
        self.screen.blit(self.button_choice, self.button_choice_rect)
        
    def new_window_deck(self):
        """Создаёт окно для выбора рубашек."""
        self.overlay = pg.Rect(0, 0, 800, 600)
        self.back_overlay = pg.Rect(0, 0, 804, 604)
        self.overlay.center = self.screen_rect.center
        self.back_overlay.center = self.overlay.center
        self.card_back_1 = pg.image.load(self.cards_back[0])
        self.card_back_2 = pg.image.load(self.cards_back[1])
        self.card_back_3 = pg.image.load(self.cards_back[2])
        self.card_back_4 = pg.image.load(self.cards_back[3])
        self.card_back_5 = pg.image.load(self.cards_back[4])
        self.card_back_6 = pg.image.load(self.cards_back[5])
        self.card_back_7 = pg.image.load(self.cards_back[6])
        self.card_back_8 = pg.image.load(self.cards_back[7])
        self.card_back_rect_1 = self.card_back_1.get_rect()
        self.card_back_rect_2 = self.card_back_2.get_rect()
        self.card_back_rect_3 = self.card_back_3.get_rect()
        self.card_back_rect_4 = self.card_back_4.get_rect()
        self.card_back_rect_5 = self.card_back_5.get_rect()
        self.card_back_rect_6 = self.card_back_6.get_rect()
        self.card_back_rect_7 = self.card_back_7.get_rect()
        self.card_back_rect_8 = self.card_back_8.get_rect()
        self.card_back_rect_1.x = self.overlay.left + 10
        self.card_back_rect_1.y = self.overlay.top + 70
        self.card_back_rect_2.x = self.overlay.left + 225
        self.card_back_rect_2.y = self.overlay.top + 70
        self.card_back_rect_3.x = self.overlay.left + 450
        self.card_back_rect_3.y = self.overlay.top + 70
        self.card_back_rect_4.right = self.overlay.right - 10
        self.card_back_rect_4.y = self.overlay.top + 70
        self.card_back_rect_5.x = self.overlay.left + 10
        self.card_back_rect_5.bottom = self.overlay.bottom - 60
        self.card_back_rect_6.x = self.overlay.left + 225
        self.card_back_rect_6.bottom = self.overlay.bottom - 60
        self.card_back_rect_7.x = self.overlay.left + 450
        self.card_back_rect_7.bottom = self.overlay.bottom - 60
        self.card_back_rect_8.right = self.overlay.right - 10
        self.card_back_rect_8.bottom = self.overlay.bottom - 60
        self.img_choice_font = self.font_for_choice_window.render("Выберите рубашку:",
                                                           True, settings.black)
        self.img_choice_font_rect = self.img_choice_font.get_rect()
        self.img_choice_font_rect.y = self.overlay.top + 10
        self.img_choice_font_rect.centerx = self.overlay.centerx
        
    def draw_new_window(self):
        """Отрисовывает окно для выбора рубашек."""
        pg.draw.rect(self.screen, settings.black, self.back_overlay)
        pg.draw.rect(self.screen, settings.yellow, self.overlay)
        self.screen.blit(self.card_back_1, self.card_back_rect_1)
        self.screen.blit(self.card_back_2, self.card_back_rect_2)
        self.screen.blit(self.card_back_3, self.card_back_rect_3)
        self.screen.blit(self.card_back_4, self.card_back_rect_4)
        self.screen.blit(self.card_back_5, self.card_back_rect_5)
        self.screen.blit(self.card_back_6, self.card_back_rect_6)
        self.screen.blit(self.card_back_7, self.card_back_rect_7)
        self.screen.blit(self.card_back_8, self.card_back_rect_8)
        self.screen.blit(self.img_choice_font, self.img_choice_font_rect)
        
    def check_mousedown(self, mouse_pos):
        """Проверяет куда щёлкнет мышь в окне выбора рубашек."""
        if self.card_back_rect_1.collidepoint(mouse_pos) and not (
            self.game.exit.check_exit
        ):
            self.card_back = pg.image.load(self.cards_back[0])
            self.choice = False
            self.game._check_mouse_pos()
            self.choice_close = 0
        elif self.card_back_rect_2.collidepoint(mouse_pos) and not (
            self.game.exit.check_exit
        ):
            self.card_back = pg.image.load(self.cards_back[1])
            self.choice = False
            self.game._check_mouse_pos()
            self.choice_close = 0
        elif self.card_back_rect_3.collidepoint(mouse_pos) and not (
            self.game.exit.check_exit
        ):
            self.card_back = pg.image.load(self.cards_back[2])
            self.choice = False
            self.game._check_mouse_pos()
            self.choice_close = 0
        elif self.card_back_rect_4.collidepoint(mouse_pos) and not (
            self.game.exit.check_exit
        ):
            self.card_back = pg.image.load(self.cards_back[3])
            self.choice = False
            self.game._check_mouse_pos()
            self.choice_close = 0
        elif self.card_back_rect_5.collidepoint(mouse_pos) and not (
            self.game.exit.check_exit
        ):
            self.card_back = pg.image.load(self.cards_back[4])
            self.choice = False
            self.game._check_mouse_pos()
            self.choice_close = 0
        elif self.card_back_rect_6.collidepoint(mouse_pos) and not (
            self.game.exit.check_exit
        ):
            self.card_back = pg.image.load(self.cards_back[5])
            self.choice = False
            self.game._check_mouse_pos()
            self.choice_close = 0
        elif self.card_back_rect_7.collidepoint(mouse_pos) and not (
            self.game.exit.check_exit
        ):
            self.card_back = pg.image.load(self.cards_back[6])
            self.choice = False
            self.game._check_mouse_pos()
            self.choice_close = 0
        elif self.card_back_rect_8.collidepoint(mouse_pos) and not (
            self.game.exit.check_exit
        ):
            self.card_back = pg.image.load(self.cards_back[7])
            self.choice = False
            self.game._check_mouse_pos()
            self.choice_close = 0
        if self.choice_close == 2:
            self.choice = False
            self.choice_close = 0
            self.game.sounds.button_vizit_check = True
