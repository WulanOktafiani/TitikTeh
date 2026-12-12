import json
import os


# Variable bantu untuk mendeklarasikan tipe data
tipe_rincian = dict[str, str | int | float | bool]
tipe_perhitungan = dict[int, tipe_rincian]

# Konstanta nama file json dan lokasinya
FILE_JSON: str = "data/kategori_perhitungan.json"


# Simpan data ke file JSON
def simpan_data(data: tipe_perhitungan) -> None:

    os.makedirs(os.path.dirname(FILE_JSON), exist_ok=True)
    with open(FILE_JSON, "w", encoding="utf-8") as file:
        # Konversi dictionary ke json
        json.dump(data, file, indent=4)


# Memuat data dari file JSON
def muat_data() -> tipe_perhitungan:

    # Jika file data/kategori_perhitungan.json tidak ada, maka dibuatkan filenya
    if not os.path.exists(FILE_JSON):
        simpan_data({})
        return {}

    # Membuka file json
    with open(FILE_JSON, "r", encoding="utf-8") as file:
        # Konversi json ke dictionary
        data_mentah: dict[str, tipe_rincian] = json.load(file)

    hasil: tipe_perhitungan = {}
    # Konversi key dari json yang awalnya str menjadi int
    for id_str in data_mentah:
        hasil[int(id_str)] = data_mentah[id_str]
    return hasil


# Variable yang berisi daftar perhitungan -> dimuat dari file json
daftar_perhitungan: tipe_perhitungan = muat_data()


# Mengambil semua data perhitungan untuk ditampilkan ke view
def ambil_semua_perhitungan() -> tipe_perhitungan:
    return daftar_perhitungan


# Mengembalikan data perhitungan tertentu ke view berdasarkan ID
def cari_perhitungan_id(id_perhitungan: int) -> tuple[tipe_rincian | None, str]:

    # Penyajian hasil pencarian
    if id_perhitungan not in daftar_perhitungan:
        return None, f"Kategori Perhitungan dengan ID {id_perhitungan} tidak ditemukan."
    else:
        return daftar_perhitungan[id_perhitungan], "Data ditemukan."


# Mengembalikan data perhitungan tertentu ke view berdasarkan nama
def cari_perhitungan_nama(nama_perhitungan: str) -> tuple[tipe_perhitungan, str]:

    hasil: tipe_perhitungan = {}

    # Menghilangkan spasi lebih di awal atau akhir teks, atau baris baru yang tidak perlu
    kata_bersih: str = nama_perhitungan.strip().lower()

    # Pemeriksaan input kosong
    if not kata_bersih:
        return {}, "Periksa kembali input Anda, tidak boleh kosong"

    # Pencarian perhitungan berdasarkan nama
    for id in daftar_perhitungan:
        info: tipe_rincian = daftar_perhitungan[id]
        nama: str = str(info["keterangan"])
        if kata_bersih in nama.lower():
            hasil[id] = info

    # Penyajian hasil pencarian, baik ditemukan atau tidak
    if not hasil:
        return {}, f"Kategori Perhitungan dengan nama {nama_perhitungan} tidak ditemukan."
    else:
        return hasil, "Data ditemukan."


# Menambahkan data perhitungan baru yang diterima dari view
def tambah_perhitungan(keterangan: str) -> tuple[bool, str]:

    # Menghilangkan spasi lebih di awal atau akhir teks, atau baris baru yang tidak perlu
    keterangan_bersih: str = keterangan.strip()

    # Validasi 1: Keterangan tidak boleh kosong
    if not keterangan_bersih:
        return False, "Gagal Tambah: Keterangan tidak boleh kosong"
    # Validasi 2: Data tidak boleh sama
    for info in daftar_perhitungan.values():
        if str(info["keterangan"]).lower() == keterangan_bersih.lower():
            return False, f"Gagal Tambah: Keterangan {keterangan_bersih} sudah terdaftar"

    # Pemberian nilai ID secara otomatis (auto-increment)
    if not daftar_perhitungan:
        id_baru : int = 1
    else:
        semua_id = daftar_perhitungan.keys()
        id_terbesar : int = max(semua_id)
        id_baru : int = id_terbesar + 1

    # Data perhitungan baru di tambahkan ke daftar perhitungan
    daftar_perhitungan[id_baru] = {"keterangan": keterangan_bersih}

    # Perbarui file json
    simpan_data(daftar_perhitungan)

    # Kembalikan nilai sesuai tipe data method
    return True, f"Kategori Perhitungan {keterangan_bersih} berhasil ditambahkan dengan ID {id_baru}."


# Mengubah data perhitungan dari data yang diterima view
def ubah_perhitungan(id_perhitungan: int, keterangan_baru: str) -> tuple[bool, str]:

    # Validasi 1: ID harus ada di dalam daftar
    if id_perhitungan not in daftar_perhitungan:
        return False, f"Gagal Ubah: Kategori Perhitungan dengan ID {id_perhitungan} tidak ditemukan"

    # Menghilangkan spasi lebih di awal atau akhir teks, atau baris baru yang tidak perlu
    keterangan_bersih: str = keterangan_baru.strip()

    # Validasi 2: Keterangan tidak boleh kosong
    if not keterangan_bersih:
        return False, "Gagal Ubah: Keterangan tidak boleh kosong"
    # Validasi 3: Data tidak boleh sama dengan data lain
    for id in daftar_perhitungan:
        if id != id_perhitungan:
            info: tipe_rincian = daftar_perhitungan[id]
            if str(info["keterangan"]).lower() == keterangan_bersih.lower():
                return False, f"Gagal Ubah: Keterangan {keterangan_bersih} sudah digunakan oleh ID {id}"

    # Simpan perubahan setelah semua validasi lolos
    daftar_perhitungan[id_perhitungan]["keterangan"] = keterangan_bersih

    # Perbarui file json
    simpan_data(daftar_perhitungan)

    # Kembalikan nilai sesuai tipe data method
    return True, f"Kategori Perhitungan dengan ID {id_perhitungan} berhasil diperbarui."


def hapus_perhitungan(id_perhitungan: int) -> tuple[bool, str]:
    # Validasi 1: ID harus ada di dalam daftar
    if id_perhitungan not in daftar_perhitungan:
        return False, f"Gagal Hapus: Kategori Perhitungan dengan ID {id_perhitungan} tidak ditemukan."

    # Validasi 2: Data tidak boleh dihapus jika masih dipakai di Kategori Persentase
    from kategori_persentase import core as core_kategori_persentase
    for info in core_kategori_persentase.ambil_semua_persentase().values():
        if info["id_kategori_perhitungan"] == id_perhitungan:
            return False, "Gagal Hapus: Kategori Perhitungan masih dipakai di Kategori Persentase."

    # Menghapus data di dictionary dengan keyword 'del'
    del daftar_perhitungan[id_perhitungan]

    # Perbarui file json
    simpan_data(daftar_perhitungan)

    # Kembalikan nilai sesuai tipe data method
    return True, f"Kategori Perhitungan ID({id_perhitungan}) berhasil dihapus."
