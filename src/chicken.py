# src/chicken.py
from src.animal import Animal
from src.item import Egg


class Chicken(Animal):
    def __init__(self, animal_id: str, name: str):
        # Memanggil constructor dari class Induk (Animal)
        super().__init__(animal_id, name)
        self.eggCount = 0
        self.productTime = 2  # Misalnya butuh 2 hari dalam game untuk bertelur

    # --- POLIMORFISME ---
    # Implementasi khusus untuk ayam saat memproduksi barang
    def produce(self) -> None:
        if not self.isHungry():
            self.eggCount += 1
            print(f"{self.name} bertelur! Total telur siap ambil: {self.eggCount}")
        else:
            print(f"{self.name} terlalu lapar untuk bertelur.")

    def getProduct(self) -> Egg:
        if self.eggCount > 0:
            self.eggCount -= 1
            print(f"Mengambil 1 telur dari {self.name}.")
            return Egg(amount=1)
        else:
            print("Belum ada telur yang siap diambil.")
            return None