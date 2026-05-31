# src/inventory.py

class Inventory:
    def __init__(self):
        # Atribut barang bermodel integer sesuai rancangan diagram
        self.wood: int = 0
        self.seed: int = 0
        self.crop: int = 0
        self.wheat: int = 0
        self.egg: int = 0
        self.milk: int = 0
        self.grass: int = 0

    def additem(self, item_name: str, qty: int) -> None:
        if hasattr(self, item_name):
            current_qty = getattr(self, item_name)
            setattr(self, item_name, current_qty + qty)
            print(f"{qty} {item_name} ditambahkan. Total: {getattr(self, item_name)}")

    def removeitem(self, item_name: str, qty: int) -> None:
        if hasattr(self, item_name):
            current_qty = getattr(self, item_name)
            if current_qty >= qty:
                setattr(self, item_name, current_qty - qty)
            else:
                print(f"{item_name} tidak cukup!")

    def getitem(self, item_name: str) -> int:
        if hasattr(self, item_name):
            return getattr(self, item_name)
        return 0