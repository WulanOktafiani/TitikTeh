import utils
from role import core


tipe_rincian = dict[str, str | int | float | bool]
tipe_role = dict[int, tipe_rincian]


def tampilkan_daftar_role(data: tipe_role) -> None:

    print("\nDAFTAR ROLE:")
    print(f"{'ID':<3} | {'Nama Role':<20}")
    print("-" * 26)

    if not data:
        print("Data role masih kosong.")
        return

    for id in data:
        info = data[id]
        print(f"{id:<3} | {info['nama_role']:<20}")


def tampilkan_detail_role(id_role: int, info: tipe_rincian) -> None:

    print(f"\nDetail Role ID {id_role}:")
    print(f"- Nama Role : {info['nama_role']}")


def tampilkan_menu_role() -> None:

    while True:
        print("\n=== MENU KELOLA ROLE ===")
        print("1. Tampilkan Semua Role")
        print("2. Cari Role berdasarkan ID")
        print("3. Cari Role berdasarkan Nama")
        print("4. Tambah Role")
        print("5. Ubah Role")
        print("6. Hapus Role")
        print("0. Kembali ke Menu Utama")

        pilihan: str = input("Pilih menu (0-6): ").strip()

        # Tampilkan semua role
        if pilihan == "1":
            utils.bersihkan_layar()
            # Mengambil semua role
            semua = core.ambil_semua_role()
            tampilkan_daftar_role(semua)

        # Cari berdasarkan ID role
        elif pilihan == "2":
            utils.bersihkan_layar()
            tampilkan_daftar_role(core.ambil_semua_role())
            id_cari: int = utils.input_angka("\nMasukkan ID Role: ")

            utils.bersihkan_layar()
            # Mencari role berdasarkan ID
            hasil, pesan = core.cari_role_id(id_cari)

            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_detail_role(id_cari, hasil)

        # Cari berdasarkan nama role
        elif pilihan == "3":
            utils.bersihkan_layar()
            tampilkan_daftar_role(core.ambil_semua_role())
            kata: str = input("\nMasukkan nama role yang dicari: ")

            utils.bersihkan_layar()
            # Mencari role berdasarkan nama
            hasil, pesan = core.cari_role_nama(kata)

            if not hasil:
                print(f"\n{pesan}")
            else:
                tampilkan_daftar_role(hasil)

        # Tambah role
        elif pilihan == "4":
            utils.bersihkan_layar()
            tampilkan_daftar_role(core.ambil_semua_role())

            nama_role: str = input("\nMasukkan nama role: ")

            utils.bersihkan_layar()
            # Menambah role baru
            sukses, pesan = core.tambah_role(nama_role)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_role(core.ambil_semua_role())

        # Ubah role
        elif pilihan == "5":
            utils.bersihkan_layar()
            tampilkan_daftar_role(core.ambil_semua_role())

            id_ubah: int = utils.input_angka("\nMasukkan ID Role yang ingin diubah: ")
            hasil_cek, pesan_cek = core.cari_role_id(id_ubah)

            if not hasil_cek:
                utils.bersihkan_layar()
                print(f"\n{pesan_cek}")
                continue

            nama_role_baru: str = input("Masukkan nama role: ")

            utils.bersihkan_layar()
            # Mengubah role berdasarkan ID
            sukses, pesan = core.ubah_role(id_ubah, nama_role_baru)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_role(core.ambil_semua_role())

        # Hapus role
        elif pilihan == "6":
            utils.bersihkan_layar()
            tampilkan_daftar_role(core.ambil_semua_role())

            id_hapus: int = utils.input_angka("\nMasukkan ID Role yang ingin dihapus: ")

            utils.bersihkan_layar()
            # Menghapus role berdasarkan ID
            sukses, pesan = core.hapus_role(id_hapus)
            print(f"\n{pesan}")

            if sukses:
                tampilkan_daftar_role(core.ambil_semua_role())

        # Kembali ke menu utama
        elif pilihan == "0":
            utils.bersihkan_layar()
            break

        # Tidak sesuai pilihan menu
        else:
            utils.bersihkan_layar()
            print("Pilihan tidak valid, silakan masukkan angka 0-6.")
