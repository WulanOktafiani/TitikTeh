import json
import os
from kategori_perhitungan import core as core_kategori_perhitungan


# Variable bantu untuk mendeklarasikan tipe data
tipe_rincian = dict[str, str | int | float | bool]
tipe_persentase = dict[int, tipe_rincian]

# Konstanta nama file json dan lokasinya
FILE_JSON: str = "data/kategori_persentase.json"


# Simpan data ke file JSON
def simpan_data(data: tipe_persentase) -> None:

    os.makedirs(os.path.dirname(FILE_JSON), exist_ok=True)
    with open(FILE_JSON, "w", encoding="utf-8") as file:
        # Konversi dictionary ke json
        json.dump(data, file, indent=4)


# Memuat data dari file JSON
def muat_data() -> tipe_persentase:

    # Jika file data/kategori_persentase.json tidak ada, maka dibuatkan filenya
    if not os.path.exists(FILE_JSON):
        simpan_data({})
        return {}

    # Membuka file json
    with open(FILE_JSON, "r", encoding="utf-8") as file:
        # Konversi json ke dictionary
        data_mentah: dict[str, tipe_rincian] = json.load(file)

    hasil: tipe_persentase = {}
    # Konversi key dari json yang awalnya str menjadi int
    for id_str in data_mentah:
        hasil[int(id_str)] = data_mentah[id_str]
    return hasil


# Variable yang berisi daftar persentase -> dimuat dari file json
daftar_persentase: tipe_persentase = muat_data()


# Mengambil semua data persentase untuk ditampilkan ke view
def ambil_semua_persentase() -> tipe_persentase:
    return daftar_persentase


# Mengembalikan data persentase tertentu ke view berdasarkan ID
def cari_persentase_id(id_persentase: int) -> tuple[tipe_rincian | None, str]:

    # Penyajian hasil pencarian
    if id_persentase not in daftar_persentase:
        return None, f"Kategori Persentase dengan ID {id_persentase} tidak ditemukan."
    else:
        return daftar_persentase[id_persentase], "Data ditemukan."


# Mengembalikan data persentase tertentu ke view berdasarkan nama
def cari_persentase_nama(nama_persentase: str) -> tuple[tipe_persentase, str]:

    hasil: tipe_persentase = {}

    # Menghilangkan spasi lebih di awal atau akhir teks, atau baris baru yang tidak perlu
    kata_bersih: str = nama_persentase.strip().lower()

    # Pemeriksaan input kosong
    if not kata_bersih:
        return {}, "Periksa kembali input Anda, tidak boleh kosong"

    # Pencarian persentase berdasarkan nama
    for id in daftar_persentase:
        info: tipe_rincian = daftar_persentase[id]
        nama: str = str(info["kategori"])
        if kata_bersih in nama.lower():
            hasil[id] = info

    # Penyajian hasil pencarian, baik ditemukan atau tidak
    if not hasil:
        return {}, f"Kategori Persentase dengan nama {nama_persentase} tidak ditemukan."
    else:
        return hasil, "Data ditemukan."


# Menambahkan data persentase baru yang diterima dari view
def tambah_persentase(id_kategori_perhitungan: int, kategori: str, persen: float) -> tuple[bool, str]:

    # Menghilangkan spasi lebih di awal atau akhir teks, atau baris baru yang tidak perlu
    kategori_bersih: str = kategori.strip()

    # Validasi 1: Id perhitungan tidak boleh negatif
    if id_kategori_perhitungan < 0:
        return False, "Gagal Tambah: Id perhitungan tidak boleh negatif"
    # Validasi 2: Kategori tidak boleh kosong
    if not kategori_bersih:
        return False, "Gagal Tambah: Kategori tidak boleh kosong"
    # Validasi 3: Persen tidak boleh negatif
    if persen < 0:
        return False, "Gagal Tambah: Persen tidak boleh negatif"
    # Validasi 4: Persen tidak boleh lebih dari 100
    if persen > 100:
        return False, "Gagal Tambah: Persen tidak boleh lebih dari 100"
    # Validasi 5: ID Perhitungan harus ada di data Kategori Perhitungan
    hasil, _ = core_kategori_perhitungan.cari_perhitungan_id(id_kategori_perhitungan)
    if hasil is None:
        return False, f"Gagal Tambah: ID Perhitungan dengan ID {id_kategori_perhitungan} tidak ditemukan"
    # Validasi 6: Data tidak boleh sama
    for info in daftar_persentase.values():
        if str(info["kategori"]).lower() == kategori_bersih.lower():
            return False, f"Gagal Tambah: Kategori {kategori_bersih} sudah terdaftar"

    # Pemberian nilai ID secara otomatis (auto-increment)
    if not daftar_persentase:
        id_baru : int = 1
    else:
        semua_id = daftar_persentase.keys()
        id_terbesar : int = max(semua_id)
        id_baru : int = id_terbesar + 1

    # Data persentase baru di tambahkan ke daftar persentase
    daftar_persentase[id_baru] = {"id_kategori_perhitungan": id_kategori_perhitungan, "kategori": kategori_bersih, "persen": persen}

    # Perbarui file json
    simpan_data(daftar_persentase)

    # Kembalikan nilai sesuai tipe data method
    return True, f"Kategori Persentase {kategori_bersih} berhasil ditambahkan dengan ID {id_baru}."


# Mengubah data persentase dari data yang diterima view
def ubah_persentase(id_persentase: int, id_kategori_perhitungan_baru: int, kategori_baru: str, persen_baru: float) -> tuple[bool, str]:

    # Validasi 1: ID harus ada di dalam daftar
    if id_persentase not in daftar_persentase:
        return False, f"Gagal Ubah: Kategori Persentase dengan ID {id_persentase} tidak ditemukan"

    # Menghilangkan spasi lebih di awal atau akhir teks, atau baris baru yang tidak perlu
    kategori_bersih: str = kategori_baru.strip()

    # Validasi 2: Id perhitungan tidak boleh negatif
    if id_kategori_perhitungan_baru < 0:
        return False, "Gagal Ubah: Id perhitungan tidak boleh negatif"
    # Validasi 3: Kategori tidak boleh kosong
    if not kategori_bersih:
        return False, "Gagal Ubah: Kategori tidak boleh kosong"
    # Validasi 4: Persen tidak boleh negatif
    if persen_baru < 0:
        return False, "Gagal Ubah: Persen tidak boleh negatif"
    # Validasi 5: Persen tidak boleh lebih dari 100
    if persen_baru > 100:
        return False, "Gagal Ubah: Persen tidak boleh lebih dari 100"
    # Validasi 6: ID Perhitungan harus ada di data Kategori Perhitungan
    hasil, _ = core_kategori_perhitungan.cari_perhitungan_id(id_kategori_perhitungan_baru)
    if hasil is None:
        return False, f"Gagal Ubah: ID Perhitungan dengan ID {id_kategori_perhitungan_baru} tidak ditemukan"
    # Validasi 7: Data tidak boleh sama dengan data lain
    for id in daftar_persentase:
        if id != id_persentase:
            info: tipe_rincian = daftar_persentase[id]
            if str(info["kategori"]).lower() == kategori_bersih.lower():
                return False, f"Gagal Ubah: Kategori {kategori_bersih} sudah digunakan oleh ID {id}"

    # Simpan perubahan setelah semua validasi lolos
    daftar_persentase[id_persentase]["id_kategori_perhitungan"] = id_kategori_perhitungan_baru
    daftar_persentase[id_persentase]["kategori"] = kategori_bersih
    daftar_persentase[id_persentase]["persen"] = persen_baru

    # Perbarui file json
    simpan_data(daftar_persentase)

    # Kembalikan nilai sesuai tipe data method
    return True, f"Kategori Persentase dengan ID {id_persentase} berhasil diperbarui."


def hapus_persentase(id_persentase: int) -> tuple[bool, str]:
    # Validasi 1: ID harus ada di dalam daftar
    if id_persentase not in daftar_persentase:
        return False, f"Gagal Hapus: Kategori Persentase dengan ID {id_persentase} tidak ditemukan."

    # Validasi 2: Data tidak boleh dihapus jika masih dipakai di Persentase Penyajian
    from persentase_penyajian import core as core_persentase_penyajian
    for info in core_persentase_penyajian.ambil_semua_relasi().values():
        if info["id_kategori_persentase"] == id_persentase:
            return False, "Gagal Hapus: Kategori Persentase masih dipakai di Persentase Penyajian."

    # Menghapus data di dictionary dengan keyword 'del'
    del daftar_persentase[id_persentase]

    # Perbarui file json
    simpan_data(daftar_persentase)

    # Kembalikan nilai sesuai tipe data method
    return True, f"Kategori Persentase ID({id_persentase}) berhasil dihapus."