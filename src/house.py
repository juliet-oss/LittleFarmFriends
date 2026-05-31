# src/house.py

class House:
    def __init__(self):
        self.level = 1
        self.maxLevel = 3  # Misalnya maksimal level 3
        self.woodRequired = 50  # Kebutuhan kayu awal

    def canUpgrade(self, player_wood: int) -> bool:
        # Mengecek apakah level belum max dan kayu mencukupi
        return self.level < self.maxLevel and player_wood >= self.woodRequired

    def upgrade(self) -> None:
        if self.level < self.maxLevel:
            self.level += 1
            self.woodRequired += 50  # Kebutuhan kayu untuk level berikutnya naik
            print(f"Hore! Rumah berhasil di-upgrade ke Level {self.level}!")
        else:
            print("Rumah sudah mencapai level maksimal.")