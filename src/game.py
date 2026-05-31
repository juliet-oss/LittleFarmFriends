# src/game.py
from src.player import Player


class Game:
    def __init__(self):
        self.player = Player(player_id="P001", name="Syafilla", x=400, y=300)

    def handle_events(self, event):
        pass

    def update(self):
        # Jalankan semua logika pembaruan di sini
        self.player.update()

    def draw(self, screen):
        self.player.draw(screen)