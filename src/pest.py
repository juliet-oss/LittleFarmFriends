# src/pest.py
from src.plant import Plant

class Pest:
    def __init__(self, pest_id: str):
        self.id = pest_id
        self.hp = 100
        self.damage = 10
        self.speed = 2

    def move(self) -> None:
        print(f"Hama (ID: {self.id}) bergerak merayap...")

    def attack(self, plant: Plant) -> None:
        print(f"Hama (ID: {self.id}) menggigit tanaman {plant.name}!")
        # Memanggil method takeDamage dari class Plant
        plant.takeDamage(self.damage)

    def takeDamage(self, dmg: int) -> None:
        self.hp -= dmg
        print(f"Hama diserang! Sisa HP Hama: {self.hp}")
        if self.isDead():
            print("Hama berhasil dikalahkan!")

    def isDead(self) -> bool:
        return self.hp <= 0