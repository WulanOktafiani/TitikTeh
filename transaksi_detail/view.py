import utils
from transaksi_detail import core
from hidangan import core as core_hidangan

tipe_rincian = dict[str, int | float]
tipe_detail = dict[int, tipe_rincian]


def tampilkan_daftar_detail(data: tipe_detail) -> None:

    print("\nDAFTAR TRANSAKSI DETAIL:")
    print(f"{'ID':<3} | {'ID Transaksi':<12} | {'Hidangan':<30} | {'Harga Jual':<10} | {'Qty':<5} | {'Sub Total':<10}")
    print("-" * 86)

    if not data:
        print("Data transaksi detail masih kosong.")
        return

    for id in data:
        info = data[id]
        hidangan, _ = core_hidangan.cari_hidangan_id(int(info["id_hidangan"]))
        nama: str = str(hidangan["nama_hidangan"]) if hidangan else "(dihapus)"
        print(f"{id:<3} | {info['id_transaksi']:<12} | {nama[:30]:<30} | {info['harga_jual']:<10} | {info['qty']:<5} | {info['sub_total']:<10}")


def tampilkan_menu_detail() -> None:

    while True:
        print("\n=== MENU TRANSAKSI DETAIL ===")
        print("1. Tampilkan Semua Detail")
        print("2. Tampilkan Detail berdasarkan ID Transaksi")
        print("0. Kembali ke Menu Utama")

        pilihan: str = input("Pilih menu (0-2): ").strip()

        if pilihan == "1":
            utils.bersihkan_layar()
            tampilkan_daftar_detail(core.ambil_semua_detail())

        elif pilihan == "2":
            utils.bersihkan_layar()
            tampilkan_daftar_detail(core.ambil_semua_detail())
            id_transaksi: int = utils.input_angka("\nMasukkan ID Transaksi: ")

            utils.bersihkan_layar()
            tampilkan_daftar_detail(core.ambil_detail_transaksi(id_transaksi))

        elif pilihan == "0":
            utils.bersihkan_layar()
            break

        else:
            utils.bersihkan_layar()
            print("Pilihan tidak valid, silakan masukkan angka 0-2.")