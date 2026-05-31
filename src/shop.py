# src/shop.py

class Shop:
    def __init__(self):
        # Atribut itemPrice: Map<string, int>
        # Kita pakai harga dasar dari class Item yang sudah dibuat sebelumnya
        self.itemPrice = {
            "Wheat": 20,
            "Egg": 15,
            "Milk": 30,
            "Grass": 5
        }

    def buyItem(self, item_name: str, qty: int) -> None:
        # Nanti disambungkan ke pengurangan koin player
        print(f"Player membeli {qty} {item_name}.")

    def sellItem(self, item_name: str, qty: int) -> None:
        # Nanti disambungkan ke penambahan koin player
        print(f"Player menjual {qty} {item_name}.")

    def getSellValue(self, item_name: str) -> int:
        # Mengambil harga dari dictionary, default 0 jika item tidak ada
        return self.itemPrice.get(item_name, 0)