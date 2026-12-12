import utils
from kategori_perhitungan import core


tipe_rincian = dict[str, str | int | float | bool]
tipe_perhitungan = dict[int, tipe_rincian]


def tampilkan_daftar_perhitungan(data: tipe_perhitungan) -> None:

    print("\nDAFTAR KATEGORI PERHITUNGAN:")
    print(f"{'ID':<3} | {'Keterangan':<20}")
    print("-" * 26)

    if not data:
        print("Data kategori perhitungan masih kosong.")
        return

    for id in data:
        info = data[id]
        print(f"{id:<3} | {info['keterangan']:<20}")


def tampilkan_detail_perhitungan(id_perhitungan: int, info: tipe_rincian) -> None:

    print(f"\nDetail Kategori Perhitungan ID {id_perhitungan}:")
    print(f"- Keterangan : {info['keterangan']}")


def tampilkan_menu_perhitungan() -> None:

    while True:
        print("\n=== MENU KELOLA KATEGORI PERHITUNGAN ===")
        print("1. Tampilkan Semua Kategori Perhitungan")
        print("2. Cari Kategori Perhitungan berdasarkan ID")
        print("3. Cari Kategori Perhitungan berdasarkan Nama")
        print("4. Tambah Kategori Perhitungan")
        print("5. Ubah Kategori Perhitungan")
        print("6. Hapus Kategori Perhitungan")
        print("0. Kembali ke Menu Utama")

        pilihan: str = input("Pilih menu (0-6): ").strip()

        # Tampilkan semua perhitungan
        if pilihan == "1":
            utils.bersihkan_layar()
            # Mengambil semua perhitungan
            semua = core.ambil_semua_perhitungan()
            tampilkan_daftar_perhitungan(semua)

        # Cari berdasarkan ID perhitungan
        elif pilihan == "2":
            utils.bersihkan_layar()
            tampilkan_daftar_perhitungan(core.ambil_semua_perhitungan())
            id_cari: int = utils.input_angka("\nMasukkan ID Kategori Perhitungan: ")

            utils.bersihkan_layar()
            # Mencari perhitungan berdasarkan ID
            hasil, pesan = core.cari_perhitungan_id(id_cari)

            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_detail_perhitungan(id_cari, hasil)

        # Cari berdasarkan nama perhitungan
        elif pilihan == "3":
            utils.bersihkan_layar()
            tampilkan_daftar_perhitungan(core.ambil_semua_perhitungan())
            kata: str = input("\nMasukkan nama kategori perhitungan yang dicari: ")

            utils.bersihkan_layar()
            # Mencari perhitungan berdasarkan nama
            hasil, pesan = core.cari_perhitungan_nama(kata)

            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_daftar_perhitungan(hasil)

        # Tambah perhitungan
        elif pilihan == "4":
            utils.bersihkan_layar()
            tampilkan_daftar_perhitungan(core.ambil_semua_perhitungan())

            keterangan: str = input("\nMasukkan keterangan: ")

            utils.bersihkan_layar()
            # Menambah perhitungan baru
            sukses, pesan = core.tambah_perhitungan(keterangan)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_perhitungan(core.ambil_semua_perhitungan())

        # Ubah perhitungan
        elif pilihan == "5":
            utils.bersihkan_layar()
            tampilkan_daftar_perhitungan(core.ambil_semua_perhitungan())

            id_ubah: int = utils.input_angka("\nMasukkan ID Kategori Perhitungan yang ingin diubah: ")
            hasil_cek, pesan_cek = core.cari_perhitungan_id(id_ubah)

            if not hasil_cek:
                utils.bersihkan_layar()
                print(f"\n{pesan_cek}")
                continue

            keterangan_baru: str = input("Masukkan keterangan: ")

            utils.bersihkan_layar()
            # Mengubah perhitungan berdasarkan ID
            sukses, pesan = core.ubah_perhitungan(id_ubah, keterangan_baru)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_perhitungan(core.ambil_semua_perhitungan())

        # Hapus perhitungan
        elif pilihan == "6":
            utils.bersihkan_layar()
            tampilkan_daftar_perhitungan(core.ambil_semua_perhitungan())

            id_hapus: int = utils.input_angka("\nMasukkan ID Kategori Perhitungan yang ingin dihapus: ")

            utils.bersihkan_layar()
            # Menghapus perhitungan berdasarkan ID
            sukses, pesan = core.hapus_perhitungan(id_hapus)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_perhitungan(core.ambil_semua_perhitungan())

        # Kembali ke menu utama
        elif pilihan == "0":
            utils.bersihkan_layar()
            break

        # Tidak sesuai pilihan menu
        else:
            utils.bersihkan_layar()
            print("Pilihan tidak valid, silakan masukkan angka 0-6.")
