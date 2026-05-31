# src/player.py
import pygame
from src.inventory import Inventory
from src.support import get_image


class Player:
    def __init__(self, player_id: str, name: str, x: int = 400, y: int = 300):
        self.id: str = player_id
        self.level: int = 1
        self.name: str = name

        self.__exp: int = 0
        self.__coin: int = 0
        self.inventory = Inventory()

        # --- ATRIBUT PERGERAKAN ---
        self.direction = pygame.math.Vector2()
        self.speed = 5  # Kecepatan jalan disesuaikan sedikit
        self.status = 'down'

        # --- ATRIBUT ANIMASI ---
        self.frame_index = 0
        self.animation_speed = 0.15
        self.animations = {'down': [], 'up': [], 'right': [], 'left': []}

        # --- [TAMBAHAN UNTUK ZOOM/BESARIN KODRAT] ---
        # Ubah angka ini untuk mengatur besar karakter (contoh: 2 = 2x lipat, 3 = 3x lipat)
        self.skala = 5

        try:
            sprite_sheet = pygame.image.load("assets/player/player_sheet.png").convert_alpha()

            # 1. Hitung ukuran asli per potong
            ori_width = sprite_sheet.get_width() // 4
            ori_height = sprite_sheet.get_height() // 3

            # 2. Hitung ukuran baru setelah dikali skala
            self.frame_width = ori_width * self.skala
            self.frame_height = ori_height * self.skala

            # Melakukan looping untuk mengambil, memperbesar, dan menyimpan frame
            for col in range(4):
                # Ambil potongan asli (kecil)
                raw_down = get_image(sprite_sheet, col, 0, ori_width, ori_height)
                raw_up = get_image(sprite_sheet, col, 1, ori_width, ori_height)
                raw_right = get_image(sprite_sheet, col, 2, ori_width, ori_height)

                # --- PROSES MEMPERBESAR (SCALE) ---
                # pygame.transform.scale(gambar_asli, (lebar_baru, tinggi_baru))
                scaled_down = pygame.transform.scale(raw_down, (self.frame_width, self.frame_height))
                scaled_up = pygame.transform.scale(raw_up, (self.frame_width, self.frame_height))
                scaled_right = pygame.transform.scale(raw_right, (self.frame_width, self.frame_height))

                # Simpan gambar yang sudah besar
                self.animations['down'].append(scaled_down)
                self.animations['up'].append(scaled_up)
                self.animations['right'].append(scaled_right)

                # Kiri = Kanan di-flip
                scaled_left = pygame.transform.flip(scaled_right, True, False)
                self.animations['left'].append(scaled_left)

            self.image = self.animations[self.status][self.frame_index]

        except FileNotFoundError:
            print("Sprite sheet belum ada! Pakai kotak merah sementara.")
            self.frame_width, self.frame_height = 32 * self.skala, 32 * self.skala
            self.image = pygame.Surface((self.frame_width, self.frame_height))
            self.image.fill((255, 0, 0))

        # --- UPDATE RECT (HITBOX) ---
        # Rect otomatis akan mengikuti ukuran self.image yang sudah besar
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)

    # --- SISA METHOD DI BAWAH INI SAMA SEMUA SEPERTI SEBELUMNYA ---
    def input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.direction.y = -1
            self.status = 'up'
        elif keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.direction.y = 1
            self.status = 'down'
        else:
            self.direction.y = 0

        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.direction.x = 1
            self.status = 'right'
        elif keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.direction.x = -1
            self.status = 'left'
        else:
            self.direction.x = 0

    def animate(self):
        if self.direction.magnitude() != 0:
            self.frame_index += self.animation_speed
            if self.frame_index >= len(self.animations[self.status]):
                self.frame_index = 0
        else:
            self.frame_index = 0

        self.image = self.animations[self.status][int(self.frame_index)]

    def move(self) -> None:
        if self.direction.magnitude() != 0:
            self.direction = self.direction.normalize()
        self.rect.x += self.direction.x * self.speed
        self.rect.y += self.direction.y * self.speed

    def update(self):
        self.input()
        self.move()
        self.animate()

    def draw(self, screen):
        screen.blit(self.image, self.rect)

    def get_coin(self) -> int:
        return self.__coin

    def add_coin(self, amount: int) -> None:
        if amount > 0: self.__coin += amount

    def get_exp(self) -> int:
        return self.__exp

    def add_exp(self, amount: int) -> None:
        if amount > 0: self.__exp += amount

    def plant(self) -> None:
        pass

    def water(self) -> None:
        pass

    def harvest(self) -> None:
        pass

    def attackPest(self) -> None:
        pass

    def sellItem(self) -> None:
        pass

    def feedAnimal(self) -> None:
        pass