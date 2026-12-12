from kategori_hidangan.view import tampilkan_menu_kategori
from kategori_perhitungan.view import tampilkan_menu_perhitungan
from kategori_penyajian.view import tampilkan_menu_penyajian
from role.view import tampilkan_menu_role
from metode_pembayaran.view import tampilkan_menu_metode
from utils import bersihkan_layar, input_angka


def tampilkan_menu_utama() -> None:

    while True:
        print("\n===================================")
        print("      APLIKASI KASIR TITIKTEH      ")
        print("===================================")
        print("1. Kategori Hidangan")
        print("2. Kategori Perhitungan")
        print("3. Kategori Penyajian")
        print("4. Role")
        print("5. Metode Pembayaran")
        print("0. Keluar Program")

        pilihan: int = input_angka("Pilih menu utama (0-5): ")

        if pilihan == 0:
            print("Terima kasih! \nProgram selesai.")
            break
        elif pilihan == 1:
            bersihkan_layar()
            tampilkan_menu_kategori()
        elif pilihan == 2:
            bersihkan_layar()
            tampilkan_menu_perhitungan()
        elif pilihan == 3:
            bersihkan_layar()
            tampilkan_menu_penyajian()
        elif pilihan == 4:
            bersihkan_layar()
            tampilkan_menu_role()
        elif pilihan == 5:
            bersihkan_layar()
            tampilkan_menu_metode()
        else:
            bersihkan_layar()
            print("Pilihan tidak valid. Silakan ulangi lagi.")