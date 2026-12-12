import json
import os
from datetime import datetime

from hidangan import core as core_hidangan
from kategori_penyajian import core as core_penyajian
from kategori_persentase import core as core_persentase
from metode_pembayaran import core as core_metode
from persentase_penyajian import core as core_relasi
from transaksi_detail import core as core_detail
from user import core as core_user

# Variable bantu untuk mendeklarasikan tipe data
tipe_rincian = dict[str, str | int | float]
tipe_transaksi = dict[int, tipe_rincian]
tipe_keranjang = list[tuple[int, int]]  # (id_hidangan, jumlah)

# Konstanta nama file json dan lokasinya
FILE_JSON: str = "data/transaksi.json"


# Simpan data ke file JSON
def simpan_data(data: tipe_transaksi) -> None:

    os.makedirs(os.path.dirname(FILE_JSON), exist_ok=True)
    with open(FILE_JSON, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


# Memuat data dari file JSON (dibuat kosong jika file belum ada)
def muat_data() -> tipe_transaksi:

    if not os.path.exists(FILE_JSON):
        simpan_data({})
        return {}

    with open(FILE_JSON, "r", encoding="utf-8") as file:
        data_mentah: dict[str, tipe_rincian] = json.load(file)

    # Konversi key dari json yang awalnya str menjadi int
    return {int(id_str): data_mentah[id_str] for id_str in data_mentah}


daftar_transaksi: tipe_transaksi = muat_data()


def ambil_semua_transaksi() -> tipe_transaksi:
    return daftar_transaksi


def cari_transaksi_id(id_transaksi: int) -> tuple[tipe_rincian | None, str]:

    if id_transaksi not in daftar_transaksi:
        return None, f"Transaksi dengan ID {id_transaksi} tidak ditemukan."
    return daftar_transaksi[id_transaksi], "Data ditemukan."


# Mengambil persentase (layanan, pajak, dll) yang berlaku untuk satu jenis penyajian
def persen_penyajian(id_penyajian: int) -> dict[str, float]:

    hasil: dict[str, float] = {}
    for info in core_relasi.ambil_semua_relasi().values():
        if info["id_kategori_penyajian"] == id_penyajian:
            data, _ = core_persentase.cari_persentase_id(int(info["id_kategori_persentase"]))
            if data:
                hasil[str(data["kategori"])] = float(data["persen"])
    return hasil


# Harga jual = harga dasar + profit + tenaga kerja + operasional (+ komisi untuk order online)
def hitung_harga_jual(harga_dasar: int, persen: dict[str, float]) -> float:

    tambahan: float = 0
    for nama in ("Target Profit", "Biaya Tenaga Kerja", "Biaya Operasional"):
        tambahan += persen.get(nama, 0)

    harga: float = harga_dasar * (1 + tambahan / 100)
    return harga * (1 + persen.get("Komisi Order Online", 0) / 100)


def metode_tunai(id_metode: int) -> bool:

    metode, _ = core_metode.cari_metode_id(id_metode)
    return bool(metode) and str(metode["keterangan"]).lower() == "tunai"


# Menghitung rincian pesanan tanpa menyimpan (untuk ditampilkan dulu ke kasir)
def hitung_rincian(id_penyajian: int, keranjang: tipe_keranjang) -> tuple[dict | None, str]:

    if core_penyajian.cari_penyajian_id(id_penyajian)[0] is None:
        return None, f"Kategori penyajian dengan ID {id_penyajian} tidak ditemukan."
    if not keranjang:
        return None, "Keranjang masih kosong."

    persen: dict[str, float] = persen_penyajian(id_penyajian)
    item_list: list[dict] = []
    subtotal: float = 0
    for id_hidangan, jumlah in keranjang:
        hidangan, _ = core_hidangan.cari_hidangan_id(id_hidangan)
        if hidangan is None or not hidangan["active"]:
            return None, f"Hidangan dengan ID {id_hidangan} tidak tersedia."
        if jumlah <= 0:
            return None, "Jumlah hidangan harus lebih dari 0."
        harga: float = hitung_harga_jual(int(hidangan["harga_dasar"]), persen)
        item_list.append({"id_hidangan": id_hidangan, "nama": hidangan["nama_hidangan"],
                          "jumlah": jumlah, "harga": harga})
        subtotal += harga * jumlah

    layanan: float = subtotal * persen.get("Biaya Layanan", 0) / 100
    pajak: float = (subtotal + layanan) * persen.get("Pajak Restoran", 0) / 100
    return {"item": item_list, "subtotal": subtotal, "layanan": layanan,
            "pajak": pajak, "bayar": subtotal + layanan + pajak}, "OK"


# Menyimpan transaksi beserta detailnya
def simpan_transaksi(id_user: int, id_penyajian: int, id_metode: int,
                     keranjang: tipe_keranjang, uang_diterima: float) -> tuple[bool, str, int]:

    if core_user.cari_user_id(id_user)[0] is None:
        return False, f"Gagal Simpan: User dengan ID {id_user} tidak ditemukan.", 0
    metode, _ = core_metode.cari_metode_id(id_metode)
    if metode is None:
        return False, f"Gagal Simpan: Metode pembayaran ID {id_metode} tidak ditemukan.", 0

    rincian, pesan = hitung_rincian(id_penyajian, keranjang)
    if rincian is None:
        return False, f"Gagal Simpan: {pesan}", 0

    bayar: float = rincian["bayar"]
    if metode_tunai(id_metode) and uang_diterima < bayar:
        return False, "Gagal Simpan: Uang yang diterima kurang.", 0

    # Non tunai: uang yang dibayar sama dengan total bayar
    uang: float = uang_diterima if metode_tunai(id_metode) else bayar

    penyajian, _ = core_penyajian.cari_penyajian_id(id_penyajian)
    kode: str = "".join(kata[0] for kata in str(penyajian["keterangan"]).split()).upper()
    sekarang: datetime = datetime.now()
    id_baru: int = max(daftar_transaksi, default=0) + 1

    daftar_transaksi[id_baru] = {
        "no_transaksi": f"TR-{kode}-{sekarang:%Y%m%d}-{id_baru:03}",
        "tanggal": f"{sekarang:%Y-%m-%d}",
        "waktu": f"{sekarang:%H:%M:%S}",
        "id_user": id_user,
        "id_kategori_penyajian": id_penyajian,
        "id_metode_pembayaran": id_metode,
        "total_transaksi": round(rincian["subtotal"], 2),
        "total_biaya_layanan": round(rincian["layanan"], 2),
        "total_pajak_restoran": round(rincian["pajak"], 2),
        "total_bayar": round(bayar, 2),
        "uang": round(uang, 2),
        "kembali": round(uang - bayar, 2),
        "laba_kotor": round(bayar * (1 - float(metode["beban_persen"]) / 100), 2),
    }
    simpan_data(daftar_transaksi)

    for item in rincian["item"]:
        core_detail.tambah_detail(id_baru, item["id_hidangan"], item["jumlah"], item["harga"])

    return True, f"Transaksi {daftar_transaksi[id_baru]['no_transaksi']} berhasil disimpan dengan ID {id_baru}.", id_baru