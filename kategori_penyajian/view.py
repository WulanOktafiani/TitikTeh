import utils
from kategori_penyajian import core


tipe_rincian = dict[str, str | int | float | bool]
tipe_penyajian = dict[int, tipe_rincian]


def tampilkan_daftar_penyajian(data: tipe_penyajian) -> None:

    print("\nDAFTAR KATEGORI PENYAJIAN:")
    print(f"{'ID':<3} | {'Keterangan':<20}")
    print("-" * 26)

    if not data:
        print("Data kategori penyajian masih kosong.")
        return

    for id in data:
        info = data[id]
        print(f"{id:<3} | {info['keterangan']:<20}")


def tampilkan_detail_penyajian(id_penyajian: int, info: tipe_rincian) -> None:

    print(f"\nDetail Kategori Penyajian ID {id_penyajian}:")
    print(f"- Keterangan : {info['keterangan']}")


def tampilkan_menu_penyajian() -> None:

    while True:
        print("\n=== MENU KELOLA KATEGORI PENYAJIAN ===")
        print("1. Tampilkan Semua Kategori Penyajian")
        print("2. Cari Kategori Penyajian berdasarkan ID")
        print("3. Cari Kategori Penyajian berdasarkan Nama")
        print("4. Tambah Kategori Penyajian")
        print("5. Ubah Kategori Penyajian")
        print("6. Hapus Kategori Penyajian")
        print("0. Kembali ke Menu Utama")

        pilihan: str = input("Pilih menu (0-6): ").strip()

        # Tampilkan semua penyajian
        if pilihan == "1":
            utils.bersihkan_layar()
            # Mengambil semua penyajian
            semua = core.ambil_semua_penyajian()
            tampilkan_daftar_penyajian(semua)

        # Cari berdasarkan ID penyajian
        elif pilihan == "2":
            utils.bersihkan_layar()
            tampilkan_daftar_penyajian(core.ambil_semua_penyajian())
            id_cari: int = utils.input_angka("\nMasukkan ID Kategori Penyajian: ")

            utils.bersihkan_layar()
            # Mencari penyajian berdasarkan ID
            hasil, pesan = core.cari_penyajian_id(id_cari)

            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_detail_penyajian(id_cari, hasil)

        # Cari berdasarkan nama penyajian
        elif pilihan == "3":
            utils.bersihkan_layar()
            tampilkan_daftar_penyajian(core.ambil_semua_penyajian())
            kata: str = input("\nMasukkan nama kategori penyajian yang dicari: ")

            utils.bersihkan_layar()
            # Mencari penyajian berdasarkan nama
            hasil, pesan = core.cari_penyajian_nama(kata)

            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_daftar_penyajian(hasil)

        # Tambah penyajian
        elif pilihan == "4":
            utils.bersihkan_layar()
            tampilkan_daftar_penyajian(core.ambil_semua_penyajian())

            keterangan: str = input("\nMasukkan keterangan: ")

            utils.bersihkan_layar()
            # Menambah penyajian baru
            sukses, pesan = core.tambah_penyajian(keterangan)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_penyajian(core.ambil_semua_penyajian())

        # Ubah penyajian
        elif pilihan == "5":
            utils.bersihkan_layar()
            tampilkan_daftar_penyajian(core.ambil_semua_penyajian())

            id_ubah: int = utils.input_angka("\nMasukkan ID Kategori Penyajian yang ingin diubah: ")
            hasil_cek, pesan_cek = core.cari_penyajian_id(id_ubah)

            if not hasil_cek:
                utils.bersihkan_layar()
                print(f"\n{pesan_cek}")
                continue

            keterangan_baru: str = input("Masukkan keterangan: ")

            utils.bersihkan_layar()
            # Mengubah penyajian berdasarkan ID
            sukses, pesan = core.ubah_penyajian(id_ubah, keterangan_baru)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_penyajian(core.ambil_semua_penyajian())

        # Hapus penyajian
        elif pilihan == "6":
            utils.bersihkan_layar()
            tampilkan_daftar_penyajian(core.ambil_semua_penyajian())

            id_hapus: int = utils.input_angka("\nMasukkan ID Kategori Penyajian yang ingin dihapus: ")

            utils.bersihkan_layar()
            # Menghapus penyajian berdasarkan ID
            sukses, pesan = core.hapus_penyajian(id_hapus)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_penyajian(core.ambil_semua_penyajian())

        # Kembali ke menu utama
        elif pilihan == "0":
            utils.bersihkan_layar()
            break

        # Tidak sesuai pilihan menu
        else:
            utils.bersihkan_layar()
            print("Pilihan tidak valid, silakan masukkan angka 0-6.")