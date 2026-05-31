# src/level.py

class Level:
    def __init__(self, level_number: int):
        self.level_number = level_number
        self.map_file = f"maps/level_{level_number}.tmx"
        self.is_unlocked = False if level_number > 1 else True

        # Tempat menyimpan objek yang dirender di level ini
        self.plants = []
        self.animals = []
        self.pests = []

    def load_map(self):
        # Nanti di sini kita gunakan library pytmx untuk membaca file .tmx
        print(f"Memuat peta dari {self.map_file}...")

    def update(self):
        # Memperbarui semua entitas di dalam level (tumbuh, gerak, dll)
        pass

    def draw(self, screen):
        # Menggambar semua tile dan objek ke layar
        pass