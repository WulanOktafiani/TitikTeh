import utils
from kategori_persentase import core


tipe_rincian = dict[str, str | int | float | bool]
tipe_persentase = dict[int, tipe_rincian]


def tampilkan_daftar_persentase(data: tipe_persentase) -> None:

    print("\nDAFTAR KATEGORI PERSENTASE:")
    print(f"{'ID':<3} | {'ID Perhitungan':<14} | {'Kategori':<20} | {'Persen':<12}")
    print("-" * 58)

    if not data:
        print("Data kategori persentase masih kosong.")
        return

    for id in data:
        info = data[id]
        print(f"{id:<3} | {info['id_kategori_perhitungan']:<14} | {info['kategori']:<20} | {info['persen']:<12}")


def tampilkan_detail_persentase(id_persentase: int, info: tipe_rincian) -> None:

    print(f"\nDetail Kategori Persentase ID {id_persentase}:")
    print(f"- ID Perhitungan : {info['id_kategori_perhitungan']}")
    print(f"- Kategori       : {info['kategori']}")
    print(f"- Persen         : {info['persen']}")


def tampilkan_menu_persentase() -> None:

    while True:
        print("\n=== MENU KELOLA KATEGORI PERSENTASE ===")
        print("1. Tampilkan Semua Kategori Persentase")
        print("2. Cari Kategori Persentase berdasarkan ID")
        print("3. Cari Kategori Persentase berdasarkan Nama")
        print("4. Tambah Kategori Persentase")
        print("5. Ubah Kategori Persentase")
        print("6. Hapus Kategori Persentase")
        print("0. Kembali ke Menu Utama")

        pilihan: str = input("Pilih menu (0-6): ").strip()

        # Tampilkan semua persentase
        if pilihan == "1":
            utils.bersihkan_layar()
            # Mengambil semua persentase
            semua = core.ambil_semua_persentase()
            tampilkan_daftar_persentase(semua)

        # Cari berdasarkan ID persentase
        elif pilihan == "2":
            utils.bersihkan_layar()
            tampilkan_daftar_persentase(core.ambil_semua_persentase())
            id_cari: int = utils.input_angka("\nMasukkan ID Kategori Persentase: ")

            utils.bersihkan_layar()
            # Mencari persentase berdasarkan ID
            hasil, pesan = core.cari_persentase_id(id_cari)

            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_detail_persentase(id_cari, hasil)

        # Cari berdasarkan nama persentase
        elif pilihan == "3":
            utils.bersihkan_layar()
            tampilkan_daftar_persentase(core.ambil_semua_persentase())
            kata: str = input("\nMasukkan nama kategori persentase yang dicari: ")

            utils.bersihkan_layar()
            # Mencari persentase berdasarkan nama
            hasil, pesan = core.cari_persentase_nama(kata)

            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_daftar_persentase(hasil)

        # Tambah persentase
        elif pilihan == "4":
            utils.bersihkan_layar()
            tampilkan_daftar_persentase(core.ambil_semua_persentase())

            id_kategori_perhitungan: int = utils.input_angka("\nMasukkan id perhitungan: ")
            kategori: str = input("Masukkan kategori: ")
            persen: float = utils.input_desimal("Masukkan persen: ")

            utils.bersihkan_layar()
            # Menambah persentase baru
            sukses, pesan = core.tambah_persentase(id_kategori_perhitungan, kategori, persen)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_persentase(core.ambil_semua_persentase())

        # Ubah persentase
        elif pilihan == "5":
            utils.bersihkan_layar()
            tampilkan_daftar_persentase(core.ambil_semua_persentase())

            id_ubah: int = utils.input_angka("\nMasukkan ID Kategori Persentase yang ingin diubah: ")
            hasil_cek, pesan_cek = core.cari_persentase_id(id_ubah)

            if not hasil_cek:
                utils.bersihkan_layar()
                print(f"\n{pesan_cek}")
                continue

            id_kategori_perhitungan_baru: int = utils.input_angka("Masukkan id perhitungan: ")
            kategori_baru: str = input("Masukkan kategori: ")
            persen_baru: float = utils.input_desimal("Masukkan persen: ")

            utils.bersihkan_layar()
            # Mengubah persentase berdasarkan ID
            sukses, pesan = core.ubah_persentase(id_ubah, id_kategori_perhitungan_baru, kategori_baru, persen_baru)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_persentase(core.ambil_semua_persentase())

        # Hapus persentase
        elif pilihan == "6":
            utils.bersihkan_layar()
            tampilkan_daftar_persentase(core.ambil_semua_persentase())

            id_hapus: int = utils.input_angka("\nMasukkan ID Kategori Persentase yang ingin dihapus: ")

            utils.bersihkan_layar()
            # Menghapus persentase berdasarkan ID
            sukses, pesan = core.hapus_persentase(id_hapus)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_persentase(core.ambil_semua_persentase())

        # Kembali ke menu utama
        elif pilihan == "0":
            utils.bersihkan_layar()
            break

        # Tidak sesuai pilihan menu
        else:
            utils.bersihkan_layar()
            print("Pilihan tidak valid, silakan masukkan angka 0-6.")