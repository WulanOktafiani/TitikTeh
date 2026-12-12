import utils
from user import core


tipe_rincian = dict[str, str | int | float | bool]
tipe_user = dict[int, tipe_rincian]


def tampilkan_daftar_user(data: tipe_user) -> None:

    print("\nDAFTAR USER:")
    print(f"{'ID':<3} | {'ID Role':<12} | {'Username':<20} | {'Password':<20} | {'Nama':<20}")
    print("-" * 87)

    if not data:
        print("Data user masih kosong.")
        return

    for id in data:
        info = data[id]
        print(f"{id:<3} | {info['id_role']:<12} | {info['username']:<20} | {'****':<20} | {info['nama']:<20}")


def tampilkan_detail_user(id_user: int, info: tipe_rincian) -> None:

    print(f"\nDetail User ID {id_user}:")
    print(f"- ID Role  : {info['id_role']}")
    print(f"- Username : {info['username']}")
    print(f"- Password : {info['password']}")
    print(f"- Nama     : {info['nama']}")


def tampilkan_menu_user() -> None:

    while True:
        print("\n=== MENU KELOLA USER ===")
        print("1. Tampilkan Semua User")
        print("2. Cari User berdasarkan ID")
        print("3. Cari User berdasarkan Nama")
        print("4. Tambah User")
        print("5. Ubah User")
        print("6. Hapus User")
        print("0. Kembali ke Menu Utama")

        pilihan: str = input("Pilih menu (0-6): ").strip()

        # Tampilkan semua user
        if pilihan == "1":
            utils.bersihkan_layar()
            # Mengambil semua user
            semua = core.ambil_semua_user()
            tampilkan_daftar_user(semua)

        # Cari berdasarkan ID user
        elif pilihan == "2":
            utils.bersihkan_layar()
            tampilkan_daftar_user(core.ambil_semua_user())
            id_cari: int = utils.input_angka("\nMasukkan ID User: ")

            utils.bersihkan_layar()
            # Mencari user berdasarkan ID
            hasil, pesan = core.cari_user_id(id_cari)

            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_detail_user(id_cari, hasil)

        # Cari berdasarkan nama user
        elif pilihan == "3":
            utils.bersihkan_layar()
            tampilkan_daftar_user(core.ambil_semua_user())
            kata: str = input("\nMasukkan nama user yang dicari: ")

            utils.bersihkan_layar()
            # Mencari user berdasarkan nama
            hasil, pesan = core.cari_user_nama(kata)

            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_daftar_user(hasil)

        # Tambah user
        elif pilihan == "4":
            utils.bersihkan_layar()
            tampilkan_daftar_user(core.ambil_semua_user())

            id_role: int = utils.input_angka("\nMasukkan id role: ")
            username: str = input("Masukkan username: ")
            password: str = input("Masukkan password: ")
            nama: str = input("Masukkan nama: ")

            utils.bersihkan_layar()
            # Menambah user baru
            sukses, pesan = core.tambah_user(id_role, username, password, nama)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_user(core.ambil_semua_user())

        # Ubah user
        elif pilihan == "5":
            utils.bersihkan_layar()
            tampilkan_daftar_user(core.ambil_semua_user())

            id_ubah: int = utils.input_angka("\nMasukkan ID User yang ingin diubah: ")
            hasil_cek, pesan_cek = core.cari_user_id(id_ubah)

            if not hasil_cek:
                utils.bersihkan_layar()
                print(f"\n{pesan_cek}")
                continue

            id_role_baru: int = utils.input_angka("Masukkan id role: ")
            username_baru: str = input("Masukkan username: ")
            password_baru: str = input("Masukkan password: ")
            nama_baru: str = input("Masukkan nama: ")

            utils.bersihkan_layar()
            # Mengubah user berdasarkan ID
            sukses, pesan = core.ubah_user(id_ubah, id_role_baru, username_baru, password_baru, nama_baru)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_user(core.ambil_semua_user())

        # Hapus user
        elif pilihan == "6":
            utils.bersihkan_layar()
            tampilkan_daftar_user(core.ambil_semua_user())

            id_hapus: int = utils.input_angka("\nMasukkan ID User yang ingin dihapus: ")

            utils.bersihkan_layar()
            # Menghapus user berdasarkan ID
            sukses, pesan = core.hapus_user(id_hapus)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_user(core.ambil_semua_user())

        # Kembali ke menu utama
        elif pilihan == "0":
            utils.bersihkan_layar()
            break

        # Tidak sesuai pilihan menu
        else:
            utils.bersihkan_layar()
            print("Pilihan tidak valid, silakan masukkan angka 0-6.")
