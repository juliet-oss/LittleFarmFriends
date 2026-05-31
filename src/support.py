# src/support.py
import pygame


def get_image(sheet, frame_col, frame_row, width, height):
    """
    Fungsi untuk memotong satu frame dari sprite sheet.
    sheet: Gambar sprite sheet utama yang sudah di-load
    frame_col: Kolom ke-berapa (dimulai dari 0)
    frame_row: Baris ke-berapa (dimulai dari 0)
    width, height: Ukuran satu frame karakter
    """
    # Membuat kanvas kosong transparan seukuran 1 frame karakter
    image = pygame.Surface((width, height), pygame.SRCALPHA)

    # Menghitung koordinat x dan y letak potongan di gambar besar
    x = frame_col * width
    y = frame_row * height

    # Menempelkan (blit) area spesifik dari gambar besar ke kanvas kosong tadi
    image.blit(sheet, (0, 0), (x, y, width, height))

    return image