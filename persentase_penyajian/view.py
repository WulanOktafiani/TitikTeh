import utils
from persentase_penyajian import core


tipe_rincian = dict[str, str | int | float | bool]
tipe_relasi = dict[int, tipe_rincian]


def tampilkan_daftar_relasi(data: tipe_relasi) -> None:

    print("\nDAFTAR PERSENTASE PENYAJIAN:")
    print(f"{'ID':<3} | {'ID Penyajian':<12} | {'ID Persentase':<13}")
    print("-" * 34)

    if not data:
        print("Data persentase penyajian masih kosong.")
        return

    for id in data:
        info = data[id]
        print(f"{id:<3} | {info['id_kategori_penyajian']:<12} | {info['id_kategori_persentase']:<13}")


def tampilkan_detail_relasi(id_relasi: int, info: tipe_rincian) -> None:

    print(f"\nDetail Persentase Penyajian ID {id_relasi}:")
    print(f"- ID Penyajian  : {info['id_kategori_penyajian']}")
    print(f"- ID Persentase : {info['id_kategori_persentase']}")


def tampilkan_menu_relasi() -> None:

    while True:
        print("\n=== MENU KELOLA PERSENTASE PENYAJIAN ===")
        print("1. Tampilkan Semua Persentase Penyajian")
        print("2. Cari Persentase Penyajian berdasarkan ID")
        print("3. Tambah Persentase Penyajian")
        print("4. Ubah Persentase Penyajian")
        print("5. Hapus Persentase Penyajian")
        print("0. Kembali ke Menu Utama")

        pilihan: str = input("Pilih menu (0-5): ").strip()

        # Tampilkan semua relasi
        if pilihan == "1":
            utils.bersihkan_layar()
            # Mengambil semua relasi
            semua = core.ambil_semua_relasi()
            tampilkan_daftar_relasi(semua)

        # Cari berdasarkan ID relasi
        elif pilihan == "2":
            utils.bersihkan_layar()
            tampilkan_daftar_relasi(core.ambil_semua_relasi())
            id_cari: int = utils.input_angka("\nMasukkan ID Persentase Penyajian: ")

            utils.bersihkan_layar()
            # Mencari relasi berdasarkan ID
            hasil, pesan = core.cari_relasi_id(id_cari)

            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_detail_relasi(id_cari, hasil)

        # Tambah relasi
        elif pilihan == "3":
            utils.bersihkan_layar()
            tampilkan_daftar_relasi(core.ambil_semua_relasi())

            id_kategori_penyajian: int = utils.input_angka("\nMasukkan id penyajian: ")
            id_kategori_persentase: int = utils.input_angka("Masukkan id persentase: ")

            utils.bersihkan_layar()
            # Menambah relasi baru
            sukses, pesan = core.tambah_relasi(id_kategori_penyajian, id_kategori_persentase)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_relasi(core.ambil_semua_relasi())

        # Ubah relasi
        elif pilihan == "4":
            utils.bersihkan_layar()
            tampilkan_daftar_relasi(core.ambil_semua_relasi())

            id_ubah: int = utils.input_angka("\nMasukkan ID Persentase Penyajian yang ingin diubah: ")
            hasil_cek, pesan_cek = core.cari_relasi_id(id_ubah)

            if not hasil_cek:
                utils.bersihkan_layar()
                print(f"\n{pesan_cek}")
                continue

            id_kategori_penyajian_baru: int = utils.input_angka("Masukkan id penyajian: ")
            id_kategori_persentase_baru: int = utils.input_angka("Masukkan id persentase: ")

            utils.bersihkan_layar()
            # Mengubah relasi berdasarkan ID
            sukses, pesan = core.ubah_relasi(id_ubah, id_kategori_penyajian_baru, id_kategori_persentase_baru)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_relasi(core.ambil_semua_relasi())

        # Hapus relasi
        elif pilihan == "5":
            utils.bersihkan_layar()
            tampilkan_daftar_relasi(core.ambil_semua_relasi())

            id_hapus: int = utils.input_angka("\nMasukkan ID Persentase Penyajian yang ingin dihapus: ")

            utils.bersihkan_layar()
            # Menghapus relasi berdasarkan ID
            sukses, pesan = core.hapus_relasi(id_hapus)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_relasi(core.ambil_semua_relasi())

        # Kembali ke menu utama
        elif pilihan == "0":
            utils.bersihkan_layar()
            break

        # Tidak sesuai pilihan menu
        else:
            utils.bersihkan_layar()
            print("Pilihan tidak valid, silakan masukkan angka 0-5.")