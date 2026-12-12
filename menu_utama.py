from kategori_hidangan.view import tampilkan_menu_kategori
from kategori_perhitungan.view import tampilkan_menu_perhitungan
from kategori_penyajian.view import tampilkan_menu_penyajian
from role.view import tampilkan_menu_role
from metode_pembayaran.view import tampilkan_menu_metode
from hidangan.view import tampilkan_menu_hidangan
from kategori_persentase.view import tampilkan_menu_persentase
from user.view import tampilkan_menu_user
from persentase_penyajian.view import tampilkan_menu_relasi
from transaksi.view import tampilkan_menu_transaksi
from transaksi_detail.view import tampilkan_menu_detail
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
        print("6. Hidangan")
        print("7. Kategori Persentase")
        print("8. User")
        print("9. Persentase Penyajian")
        print("10. Transaksi")
        print("11. Transaksi Detail")
        print("0. Keluar Program")

        pilihan: int = input_angka("Pilih menu utama (0-11): ")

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
        elif pilihan == 6:
            bersihkan_layar()
            tampilkan_menu_hidangan()
        elif pilihan == 7:
            bersihkan_layar()
            tampilkan_menu_persentase()
        elif pilihan == 8:
            bersihkan_layar()
            tampilkan_menu_user()
        elif pilihan == 9:
            bersihkan_layar()
            tampilkan_menu_relasi()
        elif pilihan == 10:
            bersihkan_layar()
            tampilkan_menu_transaksi()
        elif pilihan == 11:
            bersihkan_layar()
            tampilkan_menu_detail()
        else:
            bersihkan_layar()
            print("Pilihan tidak valid. Silakan ulangi lagi.")