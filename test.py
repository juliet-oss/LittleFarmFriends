# test_farm.py
from src.chicken import Chicken
from src.cow import Cow


def main():
    print("=== SELAMAT DATANG DI PETERNAKAN ===")

    # 1. Membeli hewan ternak (Instansiasi Objek)
    ayamku = Chicken(animal_id="C01", name="Pitik")
    sapiku = Cow(animal_id="M01", name="MooMoo")

    print("\n--- HARI 1: Produksi Pertama ---")
    # Hewan baru dibeli, default hunger = 100 (kenyang)
    ayamku.produce()
    sapiku.produce()

    print("\n--- PANEN HASIL ---")
    # Mengambil item menggunakan polimorfisme getProduct()
    telur_panen = ayamku.getProduct()
    susu_panen = sapiku.getProduct()

    # Mengecek harga jual dari item yang diwarisi dari ISellable
    if telur_panen:
        print(f"Harga jual telur: {telur_panen.getSellPrice()} koin")
    if susu_panen:
        print(f"Harga jual susu: {susu_panen.getSellPrice()} koin")

    print("\n--- HARI 2: Simulasi Kelaparan ---")
    # Mengurangi tingkat kekenyangan secara paksa untuk testing
    ayamku.hunger = 20

    # Mencoba bertelur saat lapar (Pasti gagal)
    ayamku.produce()

    print("\n--- MEMBERI MAKAN ---")
    # Memberi makan ayam agar kenyang lagi
    ayamku.feed("Wheat")

    # Mencoba bertelur lagi setelah makan
    ayamku.produce()


if __name__ == "__main__":
    main()