import utils
from hidangan import core as core_hidangan
from kategori_penyajian import core as core_penyajian
from kategori_penyajian import view as view_penyajian
from metode_pembayaran import core as core_metode
from metode_pembayaran import view as view_metode
from transaksi import core
from transaksi_detail import core as core_detail
from user import core as core_user
from user import view as view_user

tipe_rincian = dict[str, str | int | float]
tipe_transaksi = dict[int, tipe_rincian]


def tampilkan_daftar_transaksi(data: tipe_transaksi) -> None:

    print("\nDAFTAR TRANSAKSI:")
    print(f"{'ID':<3} | {'No Transaksi':<22} | {'Tanggal':<16} | {'Total Bayar':<12}")
    print("-" * 62)

    if not data:
        print("Data transaksi masih kosong.")
        return

    for id in data:
        info = data[id]
        print(f"{id:<3} | {info['no_transaksi']:<22} | {info['tanggal']:<16} | {info['total_bayar']:<12}")


def tampilkan_struk(id_transaksi: int) -> None:

    info, pesan = core.cari_transaksi_id(id_transaksi)
    if not info:
        print(f"\n{pesan}")
        return

    print("\n=========== STRUK TITIKTEH ===========")
    print(f"{info['no_transaksi']} | {info['tanggal']} {info['waktu']}")
    for item in core_detail.ambil_detail_transaksi(id_transaksi).values():
        hidangan, _ = core_hidangan.cari_hidangan_id(int(item["id_hidangan"]))
        nama: str = str(hidangan["nama_hidangan"]) if hidangan else "(dihapus)"
        print(f"{nama} x{item['qty']} = Rp{item['sub_total']:,.0f}")
    print(f"Subtotal      : Rp{info['total_transaksi']:,.1f}")
    print(f"Biaya layanan : Rp{info['total_biaya_layanan']:,.1f}")
    print(f"Pajak resto   : Rp{info['total_pajak_restoran']:,.1f}")
    print(f"Total bayar   : Rp{info['total_bayar']:,.1f}")
    print(f"Uang diterima : Rp{info['uang']:,.1f}")
    print(f"Kembalian     : Rp{info['kembali']:,.1f}")


def buat_transaksi() -> None:

    utils.bersihkan_layar()
    view_user.tampilkan_daftar_user(core_user.ambil_semua_user())
    id_user: int = utils.input_angka("\nMasukkan ID Kasir: ")
    hasil, pesan = core_user.cari_user_id(id_user)
    if not hasil:
        print(f"\n{pesan}")
        return

    view_penyajian.tampilkan_daftar_penyajian(core_penyajian.ambil_semua_penyajian())
    id_penyajian: int = utils.input_angka("\nMasukkan ID Kategori Penyajian: ")
    hasil, pesan = core_penyajian.cari_penyajian_id(id_penyajian)
    if not hasil:
        print(f"\n{pesan}")
        return

    # Menampilkan hidangan aktif dengan harga jual sesuai penyajian
    persen: dict[str, float] = core.persen_penyajian(id_penyajian)
    utils.bersihkan_layar()
    print("\nDAFTAR HIDANGAN:")
    for id, info in core_hidangan.ambil_semua_hidangan().items():
        if info["active"]:
            harga: float = core.hitung_harga_jual(int(info["harga_dasar"]), persen)
            print(f"{id:<3} | {str(info['nama_hidangan']):<32} | Rp{harga:,.0f}")

    keranjang: core.tipe_keranjang = []
    while True:
        id_hidangan: int = utils.input_angka("\nMasukkan ID hidangan (0 = selesai): ")
        if id_hidangan == 0:
            if keranjang:
                break
            print("Keranjang masih kosong.")
            continue

        hidangan, _ = core_hidangan.cari_hidangan_id(id_hidangan)
        if not hidangan or not hidangan["active"]:
            print("Hidangan tidak tersedia.")
            continue

        jumlah: int = utils.input_angka("Jumlah: ")
        if jumlah <= 0:
            print("Jumlah harus lebih dari 0.")
            continue
        keranjang.append((id_hidangan, jumlah))
        print(f"{hidangan['nama_hidangan']} x{jumlah} ditambahkan.")

    rincian, pesan = core.hitung_rincian(id_penyajian, keranjang)
    if rincian is None:
        print(f"\n{pesan}")
        return
    print(f"\nSubtotal      : Rp{rincian['subtotal']:,.1f}")
    print(f"Biaya layanan : Rp{rincian['layanan']:,.1f}")
    print(f"Pajak resto   : Rp{rincian['pajak']:,.1f}")
    print(f"Total bayar   : Rp{rincian['bayar']:,.1f}")

    view_metode.tampilkan_daftar_metode(core_metode.ambil_semua_metode())
    id_metode: int = utils.input_angka("\nMasukkan ID Metode Pembayaran: ")
    hasil, pesan = core_metode.cari_metode_id(id_metode)
    if not hasil:
        print(f"\n{pesan}")
        return

    uang: float = 0
    if core.metode_tunai(id_metode):
        uang = utils.input_desimal("Uang diterima: ")

    if not utils.input_ya_tidak("Simpan transaksi? (y/n): "):
        return

    sukses, pesan, id_baru = core.simpan_transaksi(id_user, id_penyajian, id_metode, keranjang, uang)
    utils.bersihkan_layar()
    print(f"\n{pesan}")
    if sukses:
        tampilkan_struk(id_baru)


def tampilkan_menu_transaksi() -> None:

    while True:
        print("\n=== MENU TRANSAKSI ===")
        print("1. Buat Transaksi Baru")
        print("2. Tampilkan Semua Transaksi")
        print("3. Tampilkan Struk berdasarkan ID")
        print("0. Kembali ke Menu Utama")

        pilihan: str = input("Pilih menu (0-3): ").strip()

        if pilihan == "1":
            buat_transaksi()

        elif pilihan == "2":
            utils.bersihkan_layar()
            tampilkan_daftar_transaksi(core.ambil_semua_transaksi())

        elif pilihan == "3":
            utils.bersihkan_layar()
            tampilkan_daftar_transaksi(core.ambil_semua_transaksi())
            id_cari: int = utils.input_angka("\nMasukkan ID Transaksi: ")
            utils.bersihkan_layar()
            tampilkan_struk(id_cari)

        elif pilihan == "0":
            utils.bersihkan_layar()
            break

        else:
            utils.bersihkan_layar()
            print("Pilihan tidak valid, silakan masukkan angka 0-3.")