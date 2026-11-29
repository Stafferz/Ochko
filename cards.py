import random
import pygame as pg


class Cards:
    """Колода, руки и последовательность событий одного круга."""

    FLIGHT = 380
    REVEAL = 850
    RETURN = 720
    STAGGER = 65
    PLAYER = 2

    def __init__(self, game):
        self.game = game
        self.screen = game.screen
        self.font = pg.font.Font("assets/font/far.ttf", 48)
        ranks = dict(zip(("6", "7", "8", "9", "10", "j", "q", "k", "a"),
                         (6, 7, 8, 9, 10, 2, 3, 4, 11)))
        self.values = {rank + suit: value for rank, value in ranks.items() for suit in "cdhs"}
        self.faces = {card: pg.image.load(f"assets/cards/{card}.png").convert_alpha()
                      for card in self.values}
        scale = min(0.9, self.screen.get_height() / 1050)
        self.bot_size = tuple(round(n * scale) for n in game.card_back.deck_rect.size)
        self.bot_faces = {card: self.bot_card(image) for card, image in self.faces.items()}
        self.back_source = None

    def bot_card(self, image):
        image = pg.transform.smoothscale(image, self.bot_size)
        pg.draw.rect(image, (30, 30, 30), image.get_rect(), 2, border_radius=5)
        pg.draw.rect(image, (255, 240, 182), image.get_rect().inflate(-4, -4), 1, border_radius=4)
        return image

    def reset_game(self):
        self.deck = list(self.values)
        random.shuffle(self.deck)
        self.hands = [[], [], []]
        self.active = 0
        self.revealed = 0
        self.winners = []
        self.ace_winner = None
        self.phase = "deal"
        self.elapsed = 0

    def score(self, seat, landed_only=False):
        hand = self.hands[seat]
        if landed_only and self.phase == "flight" and seat == self.active:
            hand = hand[:-1]
        if len(hand) == 2 and all(card.startswith("a") for card in hand):
            return 21
        return sum(self.values[card] for card in hand)

    def enter(self, phase):
        self.phase = phase
        self.elapsed = 0

    def take(self):
        self.hands[self.active].append(self.deck.pop())
        self.enter("flight")

    def stand(self):
        if self.active == self.PLAYER:
            self.enter("reveal")
        else:
            self.active += 1
            self.enter("deal")

    def update(self, dt):
        self.elapsed += dt
        if self.phase == "deal" and self.elapsed >= 300:
            self.take()
        elif self.phase == "flight" and self.elapsed >= self.FLIGHT:
            self.game.sounds.take_card.play()
            if len(self.hands[self.active]) < 2:
                self.enter("deal")
            elif len(self.hands[self.active]) == 2 and all(
                card.startswith("a") for card in self.hands[self.active]
            ):
                self.ace_winner = self.active
                self.enter("reveal")
            elif self.score(self.active) >= 21:
                self.enter("stand")
            else:
                self.enter("player" if self.active == self.PLAYER else "think")
        elif self.phase == "think" and self.elapsed >= 700:
            if self.game.bots.wants_card(self.hands[self.active], self.values):
                self.take()
            else:
                self.stand()
        elif self.phase == "stand" and self.elapsed >= 550:
            self.stand()
        elif self.phase == "reveal" and self.elapsed >= self.REVEAL:
            self.revealed += 1
            self.elapsed = 0
            if self.revealed == sum(bool(hand) for hand in self.hands):
                scores = [self.score(seat) for seat in range(self.revealed)]
                best = max((n for n in scores if n <= 21), default=None)
                self.winners = [seat for seat, n in enumerate(scores) if n == best]
                if self.ace_winner is not None:
                    self.winners = [self.ace_winner]
                self.enter("result")
        elif self.phase == "result" and self.elapsed >= 1000:
            if len(self.winners) == 1:
                self.game.sounds.play_win(self.winners[0] == self.PLAYER)
            self.enter("listen")
        elif self.phase == "listen" and self.elapsed >= 450:
            if not self.game.sounds.round_channel.get_busy():
                self.game.sounds.restore_music()
                self.enter("return")
        elif self.phase == "return":
            count = sum(map(len, self.hands))
            if self.elapsed >= self.RETURN + (count - 1) * self.STAGGER:
                self.game.sounds.round_channel.play(self.game.sounds.shuffle)
                self.enter("shuffle")
        elif self.phase == "shuffle" and not self.game.sounds.round_channel.get_busy():
            self.game.start_game()

    def position(self, seat, index):
        width, height = self.screen.get_size()
        if seat == self.PLAYER:
            start = self.game.bots.rects[0].right
            y = height - 20 - self.game.card_back.deck_rect.height
            limit = width - 155
        else:
            bot = self.game.bots.rects[seat]
            w, h = self.bot_size
            gap = min(w // 3, max(12, (width // 3 - w - 48) // max(1, len(self.hands[seat]) - 1)))
            start = bot.centerx - (w + gap * (len(self.hands[seat]) - 1)) // 2
            return pg.Vector2(start + index * gap, bot.bottom + 8)
        spacing = min(35, max(12, (limit - start - 131) // max(1, len(self.hands[seat]) - 1)))
        return pg.Vector2(start + index * spacing, y)

    def draw(self):
        if self.back_source is not self.game.card_back.card_back:
            self.back_source = self.game.card_back.card_back
            self.bot_back = self.bot_card(self.back_source)
        deck = pg.Vector2(self.game.card_back.deck_rect.topleft)
        number = 0
        for seat, hand in enumerate(self.hands):
            for i, card in enumerate(hand):
                pos = self.position(seat, i)
                visible = seat < self.revealed or (seat == self.PLAYER and self.phase != "reveal")
                if self.phase == "flight" and seat == self.active and i == len(hand) - 1:
                    pos = deck.lerp(pos, min(1, self.elapsed / self.FLIGHT))
                    visible = False
                if self.phase == "return":
                    t = max(0, min(1, (self.elapsed - number * self.STAGGER) / self.RETURN))
                    pos = pos.lerp(deck, t)
                    visible = t == 0
                number += 1
                if self.phase != "shuffle":
                    if seat == self.PLAYER:
                        image = self.faces[card] if visible else self.back_source
                    else:
                        image = self.bot_faces[card] if visible else self.bot_back
                    self.screen.blit(image, pos)
            if not hand or self.phase in ("shuffle", "return"):
                continue
            if seat < self.revealed or (seat == self.PLAYER and self.phase != "reveal"):
                score = self.score(seat, landed_only=True)
                label = self.font.render(str(score), True, (255, 215, 0))
                pos = self.position(seat, len(hand) - 1)
                w, h = self.game.card_back.deck_rect.size if seat == self.PLAYER else self.bot_size
                rect = label.get_rect(midleft=(pos.x + w + 8, pos.y + h // 2))
                self.screen.blit(label, rect.clamp(self.screen.get_rect()))
        if self.phase in ("result", "listen"):
            if len(self.winners) == 1:
                seat = self.winners[0]
                pos = self.position(seat, 0)
                label = self.game.bots.font.render("WIN", True, (255, 0, 0))
                rect = label.get_rect(midbottom=(pos.x + 65, pos.y))
            else:
                message = "Ничья" if self.winners else "У всех перебор"
                label = self.game.background.font_menu.render(message, True, (255, 255, 0), (0, 0, 255))
                rect = label.get_rect(center=self.screen.get_rect().center)
            self.screen.blit(label, rect)
