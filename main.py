# main.py
import sys
import pygame
from settings import *
from src.game import Game


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption(TITLE)
    clock = pygame.time.Clock()

    # Membuat objek utama dari class Game
    game = Game()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            # Meneruskan event input ke objek game
            game.handle_events(event)

        game.update()

        # Render warna latar belakang dasar (Hijau Kebun)
        screen.fill(GREEN)
        game.draw(screen)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()