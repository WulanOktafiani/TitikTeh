import json
import os
from kategori_penyajian import core as core_kategori_penyajian
from kategori_persentase import core as core_kategori_persentase


# Variable bantu untuk mendeklarasikan tipe data
tipe_rincian = dict[str, str | int | float | bool]
tipe_relasi = dict[int, tipe_rincian]

# Konstanta nama file json dan lokasinya
FILE_JSON: str = "data/persentase_penyajian.json"


# Simpan data ke file JSON
def simpan_data(data: tipe_relasi) -> None:

    os.makedirs(os.path.dirname(FILE_JSON), exist_ok=True)
    with open(FILE_JSON, "w", encoding="utf-8") as file:
        # Konversi dictionary ke json
        json.dump(data, file, indent=4)


# Memuat data dari file JSON
def muat_data() -> tipe_relasi:

    # Jika file data/persentase_penyajian.json tidak ada, maka dibuatkan filenya
    if not os.path.exists(FILE_JSON):
        simpan_data({})
        return {}

    # Membuka file json
    with open(FILE_JSON, "r", encoding="utf-8") as file:
        # Konversi json ke dictionary
        data_mentah: dict[str, tipe_rincian] = json.load(file)

    hasil: tipe_relasi = {}
    # Konversi key dari json yang awalnya str menjadi int
    for id_str in data_mentah:
        hasil[int(id_str)] = data_mentah[id_str]
    return hasil


# Variable yang berisi daftar relasi -> dimuat dari file json
daftar_relasi: tipe_relasi = muat_data()


# Mengambil semua data relasi untuk ditampilkan ke view
def ambil_semua_relasi() -> tipe_relasi:
    return daftar_relasi


# Mengembalikan data relasi tertentu ke view berdasarkan ID
def cari_relasi_id(id_relasi: int) -> tuple[tipe_rincian | None, str]:

    # Penyajian hasil pencarian
    if id_relasi not in daftar_relasi:
        return None, f"Persentase Penyajian dengan ID {id_relasi} tidak ditemukan."
    else:
        return daftar_relasi[id_relasi], "Data ditemukan."


# Menambahkan data relasi baru yang diterima dari view
def tambah_relasi(id_kategori_penyajian: int, id_kategori_persentase: int) -> tuple[bool, str]:

    # Menghilangkan spasi lebih di awal atau akhir teks, atau baris baru yang tidak perlu

    # Validasi 1: Id penyajian tidak boleh negatif
    if id_kategori_penyajian < 0:
        return False, "Gagal Tambah: Id penyajian tidak boleh negatif"
    # Validasi 2: Id persentase tidak boleh negatif
    if id_kategori_persentase < 0:
        return False, "Gagal Tambah: Id persentase tidak boleh negatif"
    # Validasi 3: ID Penyajian harus ada di data Kategori Penyajian
    hasil, _ = core_kategori_penyajian.cari_penyajian_id(id_kategori_penyajian)
    if hasil is None:
        return False, f"Gagal Tambah: ID Penyajian dengan ID {id_kategori_penyajian} tidak ditemukan"
    # Validasi 4: ID Persentase harus ada di data Kategori Persentase
    hasil, _ = core_kategori_persentase.cari_persentase_id(id_kategori_persentase)
    if hasil is None:
        return False, f"Gagal Tambah: ID Persentase dengan ID {id_kategori_persentase} tidak ditemukan"
    # Validasi 5: Data tidak boleh sama
    for info in daftar_relasi.values():
        if info["id_kategori_penyajian"] == id_kategori_penyajian and info["id_kategori_persentase"] == id_kategori_persentase:
            return False, f"Gagal Tambah: Data sudah terdaftar"

    # Pemberian nilai ID secara otomatis (auto-increment)
    if not daftar_relasi:
        id_baru : int = 1
    else:
        semua_id = daftar_relasi.keys()
        id_terbesar : int = max(semua_id)
        id_baru : int = id_terbesar + 1

    # Data relasi baru di tambahkan ke daftar relasi
    daftar_relasi[id_baru] = {"id_kategori_penyajian": id_kategori_penyajian, "id_kategori_persentase": id_kategori_persentase}

    # Perbarui file json
    simpan_data(daftar_relasi)

    # Kembalikan nilai sesuai tipe data method
    return True, f"Persentase Penyajian berhasil ditambahkan dengan ID {id_baru}."


# Mengubah data relasi dari data yang diterima view
def ubah_relasi(id_relasi: int, id_kategori_penyajian_baru: int, id_kategori_persentase_baru: int) -> tuple[bool, str]:

    # Validasi 1: ID harus ada di dalam daftar
    if id_relasi not in daftar_relasi:
        return False, f"Gagal Ubah: Persentase Penyajian dengan ID {id_relasi} tidak ditemukan"

    # Menghilangkan spasi lebih di awal atau akhir teks, atau baris baru yang tidak perlu

    # Validasi 2: Id penyajian tidak boleh negatif
    if id_kategori_penyajian_baru < 0:
        return False, "Gagal Ubah: Id penyajian tidak boleh negatif"
    # Validasi 3: Id persentase tidak boleh negatif
    if id_kategori_persentase_baru < 0:
        return False, "Gagal Ubah: Id persentase tidak boleh negatif"
    # Validasi 4: ID Penyajian harus ada di data Kategori Penyajian
    hasil, _ = core_kategori_penyajian.cari_penyajian_id(id_kategori_penyajian_baru)
    if hasil is None:
        return False, f"Gagal Ubah: ID Penyajian dengan ID {id_kategori_penyajian_baru} tidak ditemukan"
    # Validasi 5: ID Persentase harus ada di data Kategori Persentase
    hasil, _ = core_kategori_persentase.cari_persentase_id(id_kategori_persentase_baru)
    if hasil is None:
        return False, f"Gagal Ubah: ID Persentase dengan ID {id_kategori_persentase_baru} tidak ditemukan"
    # Validasi 6: Data tidak boleh sama dengan data lain
    for id in daftar_relasi:
        if id != id_relasi:
            info: tipe_rincian = daftar_relasi[id]
            if info["id_kategori_penyajian"] == id_kategori_penyajian_baru and info["id_kategori_persentase"] == id_kategori_persentase_baru:
                return False, f"Gagal Ubah: Data sudah digunakan oleh ID {id}"

    # Simpan perubahan setelah semua validasi lolos
    daftar_relasi[id_relasi]["id_kategori_penyajian"] = id_kategori_penyajian_baru
    daftar_relasi[id_relasi]["id_kategori_persentase"] = id_kategori_persentase_baru

    # Perbarui file json
    simpan_data(daftar_relasi)

    # Kembalikan nilai sesuai tipe data method
    return True, f"Persentase Penyajian dengan ID {id_relasi} berhasil diperbarui."


def hapus_relasi(id_relasi: int) -> tuple[bool, str]:
    # Validasi 1: ID harus ada di dalam daftar
    if id_relasi not in daftar_relasi:
        return False, f"Gagal Hapus: Persentase Penyajian dengan ID {id_relasi} tidak ditemukan."

    # Menghapus data di dictionary dengan keyword 'del'
    del daftar_relasi[id_relasi]

    # Perbarui file json
    simpan_data(daftar_relasi)

    # Kembalikan nilai sesuai tipe data method
    return True, f"Persentase Penyajian ID({id_relasi}) berhasil dihapus."