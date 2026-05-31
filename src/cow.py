# src/cow.py
from src.animal import Animal
from src.item import Milk


class Cow(Animal):
    def __init__(self, animal_id: str, name: str):
        super().__init__(animal_id, name)
        self.milkAmount = 0
        self.productTime = 3  # Butuh 3 hari dalam game

    # --- POLIMORFISME ---
    # Implementasi khusus untuk sapi saat memproduksi barang
    def produce(self) -> None:
        if not self.isHungry():
            self.milkAmount += 1
            print(f"{self.name} menghasilkan susu! Siap diperah: {self.milkAmount} botol")
        else:
            print(f"{self.name} butuh makan sebelum menghasilkan susu.")

    def getProduct(self) -> Milk:
        if self.milkAmount > 0:
            self.milkAmount -= 1
            print(f"Memerah 1 botol susu dari {self.name}.")
            return Milk(amount=1)
        else:
            print("Belum ada susu yang siap diperah.")
            return None