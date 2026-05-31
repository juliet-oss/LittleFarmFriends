from abc import ABC, abstractmethod

class IFeedable(ABC):
    @abstractmethod
    def feed(self, item_name: str) -> None:
        pass

class Animal(IFeedable, ABC):
    def __init__(self, animal_id: str, name: str):
        self.id = animal_id
        self.name = name
        self.hunger = 100  # 100 berarti kenyang, 0 berarti kelaparan

    def isHungry(self) -> bool:
        return self.hunger < 50

    def feed(self, item_name: str) -> None:
        # Logika umum saat hewan diberi makan
        if item_name in ["Grass", "Wheat"]:
            self.hunger = 100
            print(f"{self.name} memakan {item_name} dan sekarang kenyang!")
        else:
            print(f"{self.name} tidak mau makan {item_name}.")

    # Method abstrak yang HARUS di-override oleh class turunannya (Polimorfisme)
    @abstractmethod
    def produce(self) -> None:
        pass