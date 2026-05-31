# src/plant.py
from abc import ABC, abstractmethod

# --- INTERFACE ---
class IPlantable(ABC):
    @abstractmethod
    def plant(self) -> None:
        pass

    @abstractmethod
    def harvest(self):
        pass

class IDamageable(ABC):
    @abstractmethod
    def takeDamage(self, dmg: int) -> None:
        pass

    @abstractmethod
    def isDead(self) -> bool:
        pass

# --- CLASS UTAMA ---
class Plant(IPlantable, IDamageable):
    def __init__(self, plant_id: str, name: str, growthTime: int, health: int):
        self.id = plant_id
        self.name = name
        self.growthTime = growthTime
        self.health = health
        self.isWatered = False

    def plant(self) -> None:
        print(f"Tanaman {self.name} (ID: {self.id}) ditanam.")

    def grow(self) -> None:
        if self.isWatered:
            print(f"{self.name} sedang tumbuh...")
        else:
            print(f"{self.name} butuh air untuk tumbuh!")

    def water(self) -> None:
        self.isWatered = True
        print(f"{self.name} telah disiram.")

    def harvest(self):
        print(f"{self.name} dipanen!")
        # Nanti ini akan me-return objek Item sesuai class diagram
        return None

    def takeDamage(self, dmg: int) -> None:
        self.health -= dmg
        print(f"Awas! {self.name} diserang. Sisa health: {self.health}")

    def isDead(self) -> bool:
        return self.health <= 0