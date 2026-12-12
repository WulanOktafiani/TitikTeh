import utils
from metode_pembayaran import core


tipe_rincian = dict[str, str | int | float | bool]
tipe_metode = dict[int, tipe_rincian]


def tampilkan_daftar_metode(data: tipe_metode) -> None:

    print("\nDAFTAR METODE PEMBAYARAN:")
    print(f"{'ID':<3} | {'Keterangan':<20} | {'Beban Persen':<12}")
    print("-" * 41)

    if not data:
        print("Data metode pembayaran masih kosong.")
        return

    for id in data:
        info = data[id]
        print(f"{id:<3} | {info['keterangan']:<20} | {info['beban_persen']:<12}")


def tampilkan_detail_metode(id_metode: int, info: tipe_rincian) -> None:

    print(f"\nDetail Metode Pembayaran ID {id_metode}:")
    print(f"- Keterangan   : {info['keterangan']}")
    print(f"- Beban Persen : {info['beban_persen']}")


def tampilkan_menu_metode() -> None:

    while True:
        print("\n=== MENU KELOLA METODE PEMBAYARAN ===")
        print("1. Tampilkan Semua Metode Pembayaran")
        print("2. Cari Metode Pembayaran berdasarkan ID")
        print("3. Cari Metode Pembayaran berdasarkan Nama")
        print("4. Tambah Metode Pembayaran")
        print("5. Ubah Metode Pembayaran")
        print("6. Hapus Metode Pembayaran")
        print("0. Kembali ke Menu Utama")

        pilihan: str = input("Pilih menu (0-6): ").strip()

        # Tampilkan semua metode
        if pilihan == "1":
            utils.bersihkan_layar()
            # Mengambil semua metode
            semua = core.ambil_semua_metode()
            tampilkan_daftar_metode(semua)

        # Cari berdasarkan ID metode
        elif pilihan == "2":
            utils.bersihkan_layar()
            tampilkan_daftar_metode(core.ambil_semua_metode())
            id_cari: int = utils.input_angka("\nMasukkan ID Metode Pembayaran: ")

            utils.bersihkan_layar()
            # Mencari metode berdasarkan ID
            hasil, pesan = core.cari_metode_id(id_cari)

            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_detail_metode(id_cari, hasil)

        # Cari berdasarkan nama metode
        elif pilihan == "3":
            utils.bersihkan_layar()
            tampilkan_daftar_metode(core.ambil_semua_metode())
            kata: str = input("\nMasukkan nama metode pembayaran yang dicari: ")

            utils.bersihkan_layar()
            # Mencari metode berdasarkan nama
            hasil, pesan = core.cari_metode_nama(kata)

            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_daftar_metode(hasil)

        # Tambah metode
        elif pilihan == "4":
            utils.bersihkan_layar()
            tampilkan_daftar_metode(core.ambil_semua_metode())

            keterangan: str = input("\nMasukkan keterangan: ")
            beban_persen: float = utils.input_desimal("Masukkan beban persen: ")

            utils.bersihkan_layar()
            # Menambah metode baru
            sukses, pesan = core.tambah_metode(keterangan, beban_persen)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_metode(core.ambil_semua_metode())

        # Ubah metode
        elif pilihan == "5":
            utils.bersihkan_layar()
            tampilkan_daftar_metode(core.ambil_semua_metode())

            id_ubah: int = utils.input_angka("\nMasukkan ID Metode Pembayaran yang ingin diubah: ")
            hasil_cek, pesan_cek = core.cari_metode_id(id_ubah)

            if not hasil_cek:
                utils.bersihkan_layar()
                print(f"\n{pesan_cek}")
                continue

            keterangan_baru: str = input("Masukkan keterangan: ")
            beban_persen_baru: float = utils.input_desimal("Masukkan beban persen: ")

            utils.bersihkan_layar()
            # Mengubah metode berdasarkan ID
            sukses, pesan = core.ubah_metode(id_ubah, keterangan_baru, beban_persen_baru)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_metode(core.ambil_semua_metode())

        # Hapus metode
        elif pilihan == "6":
            utils.bersihkan_layar()
            tampilkan_daftar_metode(core.ambil_semua_metode())

            id_hapus: int = utils.input_angka("\nMasukkan ID Metode Pembayaran yang ingin dihapus: ")

            utils.bersihkan_layar()
            # Menghapus metode berdasarkan ID
            sukses, pesan = core.hapus_metode(id_hapus)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_metode(core.ambil_semua_metode())

        # Kembali ke menu utama
        elif pilihan == "0":
            utils.bersihkan_layar()
            break

        # Tidak sesuai pilihan menu
        else:
            utils.bersihkan_layar()
            print("Pilihan tidak valid, silakan masukkan angka 0-6.")