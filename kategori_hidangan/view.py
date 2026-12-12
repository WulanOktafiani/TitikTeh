import utils
from kategori_hidangan import core


tipe_rincian = dict[str, str | bool]
tipe_kategori = dict[int, tipe_rincian]


def tampilkan_daftar_kategori(data: tipe_kategori) -> None:

    print("\nDAFTAR KATEGORI:")
    print(f"{'ID':<3} | {'Nama Kategori':<20} | {'Hidangan?':^10}")
    print("-" * 40)

    if not data:
        print("Data kategori masih kosong.")
        return

    for id in data:
        info = data[id]
        status: str = "Tidak" 
        if info["is_hidangan"]:
            status = "Ya"
        print(f"{id:<3} | {info['nama_kategori']:<20} | {status:^10}")


def tampilkan_detail_kategori(id_kategori: int, info: tipe_rincian) -> None:

    status: str = "Tidak"
    if info["is_hidangan"]:
        status = "Ya"
    print(f"\nDetail Kategori ID {id_kategori}:")
    print(f"- Nama Kategori : {info['nama_kategori']}")
    print(f"- Hidangan?     : {status}")


def tampilkan_menu_kategori() -> None:

    while True:
        print("\n=== MENU KELOLA KATEGORI ===")
        print("1. Tampilkan Semua Kategori")
        print("2. Cari Kategori berdasarkan ID")
        print("3. Cari Kategori berdasarkan Nama")
        print("4. Tambah Kategori")
        print("5. Ubah Kategori")
        print("6. Hapus Kategori")
        print("0. Kembali ke Menu Utama")

        pilihan: str = input("Pilih menu (0-6): ").strip()

        # Tampilkan semua kategori
        if pilihan == "1":
            utils.bersihkan_layar()
            # Mengambil semua kategori
            semua = core.ambil_semua_kategori()
            tampilkan_daftar_kategori(semua)

        # Cari kategori berdasarkan ID
        elif pilihan == "2":
            utils.bersihkan_layar()
            tampilkan_daftar_kategori(core.ambil_semua_kategori())
            id_cari: int = utils.input_angka("\nMasukkan ID Kategori: ")

            utils.bersihkan_layar()
            # Mencari kategori berdasarkan ID
            hasil, pesan = core.cari_kategori_id(id_cari)

            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_detail_kategori(id_cari, hasil)

        # Cari kategori berdasarkan nama
        elif pilihan == "3":
            utils.bersihkan_layar()
            tampilkan_daftar_kategori(core.ambil_semua_kategori())
            kata: str = input("\nMasukkan nama kategori yang dicari: ")

            utils.bersihkan_layar()
            # Mencari kategori berdasarkan nama
            hasil, pesan = core.cari_kategori_nama(kata)

            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_daftar_kategori(hasil)

        # Tambah kategori
        elif pilihan == "4":
            utils.bersihkan_layar()
            tampilkan_daftar_kategori(core.ambil_semua_kategori())

            nama: str = input("\nMasukkan nama kategori baru: ")
            is_hidangan: bool = utils.input_ya_tidak("Apakah ini kategori hidangan? (y/n): ")

            utils.bersihkan_layar()
            # Menambah kategori baru
            sukses, pesan = core.tambah_kategori(nama, is_hidangan)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_kategori(core.ambil_semua_kategori())

        # Ubah kategori
        elif pilihan == "5":
            utils.bersihkan_layar()
            tampilkan_daftar_kategori(core.ambil_semua_kategori())

            id_ubah: int = utils.input_angka("\nMasukkan ID Kategori yang ingin diubah: ")
            hasil_cek, pesan_cek = core.cari_kategori_id(id_ubah)

            if not hasil_cek:
                utils.bersihkan_layar()
                print(f"\n{pesan_cek}")
                continue

            nama_baru: str = input("Masukkan nama kategori baru: ")
            is_hidangan_baru: bool = utils.input_ya_tidak(
                "Apakah ini kategori hidangan? (y/n): "
            )

            utils.bersihkan_layar()
            # Mengubah kategori berdasarkan ID
            sukses, pesan = core.ubah_kategori(id_ubah, nama_baru, is_hidangan_baru)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_kategori(core.ambil_semua_kategori())

        # Hapus kategori
        elif pilihan == "6":
            utils.bersihkan_layar()
            tampilkan_daftar_kategori(core.ambil_semua_kategori())

            id_hapus: int = utils.input_angka("\nMasukkan ID Kategori yang ingin dihapus: ")

            utils.bersihkan_layar()
            # Menghapus kategori berdasarkan ID
            sukses, pesan = core.hapus_kategori(id_hapus)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_kategori(core.ambil_semua_kategori())

        # Kembali ke menu utama
        elif pilihan == "0":
            utils.bersihkan_layar()
            break

        # Tidak sesuai pilihan menu
        else:
            utils.bersihkan_layar()
            print("Pilihan tidak valid, silakan masukkan angka 0-6.")