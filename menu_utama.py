from utils import bersihkan_layar, input_angka


def tampilkan_menu_utama() -> None:

    while True:
        print("\n===================================")
        print("      APLIKASI KASIR TITIKTEH      ")
        print("===================================")
        print("0. Keluar Program")

        pilihan: int = input_angka("Pilih menu utama (0-0): ")

        if pilihan == 0:
            print("Terima kasih! \nProgram selesai.")
            break
        else:
            bersihkan_layar()
            print("Pilihan tidak valid. Silakan ulangi lagi.")