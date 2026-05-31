# src/item.py
from abc import ABC, abstractmethod

# Membuat Interface ISellable
class ISellable(ABC):
    @abstractmethod
    def getSellPrice(self) -> int:
        pass

# Mengimplementasikan turunan barang
class Wheat(ISellable):
    def __init__(self, amount: int = 1):
        self.amount = amount
        self.base_price = 20 # Contoh harga satuan

    def getSellPrice(self) -> int:
        return self.amount * self.base_price

class Egg(ISellable):
    def __init__(self, amount: int = 1):
        self.amount = amount
        self.base_price = 15

    def getSellPrice(self) -> int:
        return self.amount * self.base_price

class Milk(ISellable):
    def __init__(self, amount: int = 1):
        self.amount = amount
        self.base_price = 30

    def getSellPrice(self) -> int:
        return self.amount * self.base_price

class Grass(ISellable):
    def __init__(self, amount: int = 1):
        self.amount = amount
        self.base_price = 5

    def getSellPrice(self) -> int:
        return self.amount * self.base_price