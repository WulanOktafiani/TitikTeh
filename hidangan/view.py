import utils
from hidangan import core


tipe_rincian = dict[str, str | int | float | bool]
tipe_hidangan = dict[int, tipe_rincian]


def tampilkan_daftar_hidangan(data: tipe_hidangan) -> None:

    print("\nDAFTAR HIDANGAN:")
    print(f"{'ID':<3} | {'ID Kategori':<12} | {'Nama Hidangan':<20} | {'Deskripsi':<30} | {'Harga Dasar':<12} | {'Rekomendasi':^11} | {'Best Seller':^11} | {'Pedas':^10} | {'Aktif':^10}")
    print("-" * 143)

    if not data:
        print("Data hidangan masih kosong.")
        return

    for id in data:
        info = data[id]
        status_recommended: str = "Tidak"
        if info["recommended"]:
            status_recommended = "Ya"
        status_best_seller: str = "Tidak"
        if info["best_seller"]:
            status_best_seller = "Ya"
        status_spicy: str = "Tidak"
        if info["spicy"]:
            status_spicy = "Ya"
        status_active: str = "Tidak"
        if info["active"]:
            status_active = "Ya"
        print(f"{id:<3} | {info['id_kategori']:<12} | {info['nama_hidangan']:<20} | {info['deskripsi'][:30]:<30} | {info['harga_dasar']:<12} | {status_recommended:^11} | {status_best_seller:^11} | {status_spicy:^10} | {status_active:^10}")


def tampilkan_detail_hidangan(id_hidangan: int, info: tipe_rincian) -> None:

    status_recommended: str = "Tidak"
    if info["recommended"]:
        status_recommended = "Ya"
    status_best_seller: str = "Tidak"
    if info["best_seller"]:
        status_best_seller = "Ya"
    status_spicy: str = "Tidak"
    if info["spicy"]:
        status_spicy = "Ya"
    status_active: str = "Tidak"
    if info["active"]:
        status_active = "Ya"
    print(f"\nDetail Hidangan ID {id_hidangan}:")
    print(f"- ID Kategori   : {info['id_kategori']}")
    print(f"- Nama Hidangan : {info['nama_hidangan']}")
    print(f"- Deskripsi     : {info['deskripsi']}")
    print(f"- Harga Dasar   : {info['harga_dasar']}")
    print(f"- Rekomendasi   : {status_recommended}")
    print(f"- Best Seller   : {status_best_seller}")
    print(f"- Pedas         : {status_spicy}")
    print(f"- Aktif         : {status_active}")


def tampilkan_menu_hidangan() -> None:

    while True:
        print("\n=== MENU KELOLA HIDANGAN ===")
        print("1. Tampilkan Semua Hidangan")
        print("2. Cari Hidangan berdasarkan ID")
        print("3. Cari Hidangan berdasarkan Nama")
        print("4. Tambah Hidangan")
        print("5. Ubah Hidangan")
        print("6. Hapus Hidangan")
        print("0. Kembali ke Menu Utama")

        pilihan: str = input("Pilih menu (0-6): ").strip()

        # Tampilkan semua hidangan
        if pilihan == "1":
            utils.bersihkan_layar()
            # Mengambil semua hidangan
            semua = core.ambil_semua_hidangan()
            tampilkan_daftar_hidangan(semua)

        # Cari berdasarkan ID hidangan
        elif pilihan == "2":
            utils.bersihkan_layar()
            tampilkan_daftar_hidangan(core.ambil_semua_hidangan())
            id_cari: int = utils.input_angka("\nMasukkan ID Hidangan: ")

            utils.bersihkan_layar()
            # Mencari hidangan berdasarkan ID
            hasil, pesan = core.cari_hidangan_id(id_cari)

            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_detail_hidangan(id_cari, hasil)

        # Cari berdasarkan nama hidangan
        elif pilihan == "3":
            utils.bersihkan_layar()
            tampilkan_daftar_hidangan(core.ambil_semua_hidangan())
            kata: str = input("\nMasukkan nama hidangan yang dicari: ")

            utils.bersihkan_layar()
            # Mencari hidangan berdasarkan nama
            hasil, pesan = core.cari_hidangan_nama(kata)

            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_daftar_hidangan(hasil)

        # Tambah hidangan
        elif pilihan == "4":
            utils.bersihkan_layar()
            tampilkan_daftar_hidangan(core.ambil_semua_hidangan())

            id_kategori: int = utils.input_angka("\nMasukkan id kategori: ")
            nama_hidangan: str = input("Masukkan nama hidangan: ")
            deskripsi: str = input("Masukkan deskripsi: ")
            harga_dasar: int = utils.input_angka("Masukkan harga dasar: ")
            recommended: bool = utils.input_ya_tidak("Apakah hidangan ini rekomendasi? (y/n): ")
            best_seller: bool = utils.input_ya_tidak("Apakah hidangan ini best seller? (y/n): ")
            spicy: bool = utils.input_ya_tidak("Apakah hidangan ini pedas? (y/n): ")
            active: bool = utils.input_ya_tidak("Apakah hidangan ini aktif dijual? (y/n): ")

            utils.bersihkan_layar()
            # Menambah hidangan baru
            sukses, pesan = core.tambah_hidangan(id_kategori, nama_hidangan, deskripsi, harga_dasar, recommended, best_seller, spicy, active)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_hidangan(core.ambil_semua_hidangan())

        # Ubah hidangan
        elif pilihan == "5":
            utils.bersihkan_layar()
            tampilkan_daftar_hidangan(core.ambil_semua_hidangan())

            id_ubah: int = utils.input_angka("\nMasukkan ID Hidangan yang ingin diubah: ")
            hasil_cek, pesan_cek = core.cari_hidangan_id(id_ubah)

            if not hasil_cek:
                utils.bersihkan_layar()
                print(f"\n{pesan_cek}")
                continue

            id_kategori_baru: int = utils.input_angka("Masukkan id kategori: ")
            nama_hidangan_baru: str = input("Masukkan nama hidangan: ")
            deskripsi_baru: str = input("Masukkan deskripsi: ")
            harga_dasar_baru: int = utils.input_angka("Masukkan harga dasar: ")
            recommended_baru: bool = utils.input_ya_tidak("Apakah hidangan ini rekomendasi? (y/n): ")
            best_seller_baru: bool = utils.input_ya_tidak("Apakah hidangan ini best seller? (y/n): ")
            spicy_baru: bool = utils.input_ya_tidak("Apakah hidangan ini pedas? (y/n): ")
            active_baru: bool = utils.input_ya_tidak("Apakah hidangan ini aktif dijual? (y/n): ")

            utils.bersihkan_layar()
            # Mengubah hidangan berdasarkan ID
            sukses, pesan = core.ubah_hidangan(id_ubah, id_kategori_baru, nama_hidangan_baru, deskripsi_baru, harga_dasar_baru, recommended_baru, best_seller_baru, spicy_baru, active_baru)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_hidangan(core.ambil_semua_hidangan())

        # Hapus hidangan
        elif pilihan == "6":
            utils.bersihkan_layar()
            tampilkan_daftar_hidangan(core.ambil_semua_hidangan())

            id_hapus: int = utils.input_angka("\nMasukkan ID Hidangan yang ingin dihapus: ")

            utils.bersihkan_layar()
            # Menghapus hidangan berdasarkan ID
            sukses, pesan = core.hapus_hidangan(id_hapus)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_hidangan(core.ambil_semua_hidangan())

        # Kembali ke menu utama
        elif pilihan == "0":
            utils.bersihkan_layar()
            break

        # Tidak sesuai pilihan menu
        else:
            utils.bersihkan_layar()
            print("Pilihan tidak valid, silakan masukkan angka 0-6.")
