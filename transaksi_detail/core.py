import json
import os

# Variable bantu untuk mendeklarasikan tipe data
tipe_rincian = dict[str, int | float]
tipe_detail = dict[int, tipe_rincian]

# Konstanta nama file json dan lokasinya
FILE_JSON: str = "data/transaksi_detail.json"


# Simpan data ke file JSON
def simpan_data(data: tipe_detail) -> None:

    os.makedirs(os.path.dirname(FILE_JSON), exist_ok=True)
    with open(FILE_JSON, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


# Memuat data dari file JSON (dibuat kosong jika file belum ada)
def muat_data() -> tipe_detail:

    if not os.path.exists(FILE_JSON):
        simpan_data({})
        return {}

    with open(FILE_JSON, "r", encoding="utf-8") as file:
        data_mentah: dict[str, tipe_rincian] = json.load(file)

    # Konversi key dari json yang awalnya str menjadi int
    return {int(id_str): data_mentah[id_str] for id_str in data_mentah}


daftar_detail: tipe_detail = muat_data()


def ambil_semua_detail() -> tipe_detail:
    return daftar_detail


# Mengambil semua rincian hidangan milik satu transaksi
def ambil_detail_transaksi(id_transaksi: int) -> tipe_detail:

    hasil: tipe_detail = {}
    for id_detail, info in daftar_detail.items():
        if info["id_transaksi"] == id_transaksi:
            hasil[id_detail] = info
    return hasil


# Menambahkan rincian hidangan (dipanggil oleh modul transaksi)
def tambah_detail(id_transaksi: int, id_hidangan: int, qty: int, harga_jual: float) -> tuple[bool, str]:

    if qty <= 0:
        return False, "Gagal Tambah: Jumlah harus lebih dari 0."

    id_baru: int = max(daftar_detail, default=0) + 1
    daftar_detail[id_baru] = {
        "id_transaksi": id_transaksi,
        "id_hidangan": id_hidangan,
        "harga_jual": round(harga_jual, 2),
        "qty": qty,
        "sub_total": round(harga_jual * qty, 2),
    }
    simpan_data(daftar_detail)
    return True, f"Detail transaksi berhasil ditambahkan dengan ID {id_baru}."