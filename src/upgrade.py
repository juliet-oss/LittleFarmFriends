# src/upgrade_system.py
from src.house import House
from src.inventory import Inventory


class UpgradeSystem:
    def __init__(self):
        self.woodCost = 0  # Akan disesuaikan dengan kebutuhan rumah

    def upgradeHouse(self, house: House, player_inventory: Inventory) -> None:
        self.woodCost = house.woodRequired
        current_wood = player_inventory.getitem("wood")

        if house.canUpgrade(current_wood):
            # Kurangi kayu dari inventory
            player_inventory.removeitem("wood", self.woodCost)
            # Jalankan proses upgrade di class House
            house.upgrade()
            print(f"Sisa kayu sekarang: {player_inventory.getitem('wood')}")
        else:
            print(f"Gagal upgrade! Butuh {self.woodCost} kayu, tapi kamu hanya punya {current_wood}.")