import json
import os


# Variable bantu untuk mendeklarasikan tipe data
tipe_rincian = dict[str, str | int | float | bool]
tipe_penyajian = dict[int, tipe_rincian]

# Konstanta nama file json dan lokasinya
FILE_JSON: str = "data/kategori_penyajian.json"


# Simpan data ke file JSON
def simpan_data(data: tipe_penyajian) -> None:

    os.makedirs(os.path.dirname(FILE_JSON), exist_ok=True)
    with open(FILE_JSON, "w", encoding="utf-8") as file:
        # Konversi dictionary ke json
        json.dump(data, file, indent=4)


# Memuat data dari file JSON
def muat_data() -> tipe_penyajian:

    # Jika file data/kategori_penyajian.json tidak ada, maka dibuatkan filenya
    if not os.path.exists(FILE_JSON):
        simpan_data({})
        return {}

    # Membuka file json
    with open(FILE_JSON, "r", encoding="utf-8") as file:
        # Konversi json ke dictionary
        data_mentah: dict[str, tipe_rincian] = json.load(file)

    hasil: tipe_penyajian = {}
    # Konversi key dari json yang awalnya str menjadi int
    for id_str in data_mentah:
        hasil[int(id_str)] = data_mentah[id_str]
    return hasil


# Variable yang berisi daftar penyajian -> dimuat dari file json
daftar_penyajian: tipe_penyajian = muat_data()


# Mengambil semua data penyajian untuk ditampilkan ke view
def ambil_semua_penyajian() -> tipe_penyajian:
    return daftar_penyajian


# Mengembalikan data penyajian tertentu ke view berdasarkan ID
def cari_penyajian_id(id_penyajian: int) -> tuple[tipe_rincian | None, str]:

    # Penyajian hasil pencarian
    if id_penyajian not in daftar_penyajian:
        return None, f"Kategori Penyajian dengan ID {id_penyajian} tidak ditemukan."
    else:
        return daftar_penyajian[id_penyajian], "Data ditemukan."


# Mengembalikan data penyajian tertentu ke view berdasarkan nama
def cari_penyajian_nama(nama_penyajian: str) -> tuple[tipe_penyajian, str]:

    hasil: tipe_penyajian = {}

    # Menghilangkan spasi lebih di awal atau akhir teks, atau baris baru yang tidak perlu
    kata_bersih: str = nama_penyajian.strip().lower()

    # Pemeriksaan input kosong
    if not kata_bersih:
        return {}, "Periksa kembali input Anda, tidak boleh kosong"

    # Pencarian penyajian berdasarkan nama
    for id in daftar_penyajian:
        info: tipe_rincian = daftar_penyajian[id]
        nama: str = str(info["keterangan"])
        if kata_bersih in nama.lower():
            hasil[id] = info

    # Penyajian hasil pencarian, baik ditemukan atau tidak
    if not hasil:
        return {}, f"Kategori Penyajian dengan nama {nama_penyajian} tidak ditemukan."
    else:
        return hasil, "Data ditemukan."


# Menambahkan data penyajian baru yang diterima dari view
def tambah_penyajian(keterangan: str) -> tuple[bool, str]:

    # Menghilangkan spasi lebih di awal atau akhir teks, atau baris baru yang tidak perlu
    keterangan_bersih: str = keterangan.strip()

    # Validasi 1: Keterangan tidak boleh kosong
    if not keterangan_bersih:
        return False, "Gagal Tambah: Keterangan tidak boleh kosong"
    # Validasi 2: Data tidak boleh sama
    for info in daftar_penyajian.values():
        if str(info["keterangan"]).lower() == keterangan_bersih.lower():
            return False, f"Gagal Tambah: Keterangan {keterangan_bersih} sudah terdaftar"

    # Pemberian nilai ID secara otomatis (auto-increment)
    if not daftar_penyajian:
        id_baru : int = 1
    else:
        semua_id = daftar_penyajian.keys()
        id_terbesar : int = max(semua_id)
        id_baru : int = id_terbesar + 1

    # Data penyajian baru di tambahkan ke daftar penyajian
    daftar_penyajian[id_baru] = {"keterangan": keterangan_bersih}

    # Perbarui file json
    simpan_data(daftar_penyajian)

    # Kembalikan nilai sesuai tipe data method
    return True, f"Kategori Penyajian {keterangan_bersih} berhasil ditambahkan dengan ID {id_baru}."


# Mengubah data penyajian dari data yang diterima view
def ubah_penyajian(id_penyajian: int, keterangan_baru: str) -> tuple[bool, str]:

    # Validasi 1: ID harus ada di dalam daftar
    if id_penyajian not in daftar_penyajian:
        return False, f"Gagal Ubah: Kategori Penyajian dengan ID {id_penyajian} tidak ditemukan"

    # Menghilangkan spasi lebih di awal atau akhir teks, atau baris baru yang tidak perlu
    keterangan_bersih: str = keterangan_baru.strip()

    # Validasi 2: Keterangan tidak boleh kosong
    if not keterangan_bersih:
        return False, "Gagal Ubah: Keterangan tidak boleh kosong"
    # Validasi 3: Data tidak boleh sama dengan data lain
    for id in daftar_penyajian:
        if id != id_penyajian:
            info: tipe_rincian = daftar_penyajian[id]
            if str(info["keterangan"]).lower() == keterangan_bersih.lower():
                return False, f"Gagal Ubah: Keterangan {keterangan_bersih} sudah digunakan oleh ID {id}"

    # Simpan perubahan setelah semua validasi lolos
    daftar_penyajian[id_penyajian]["keterangan"] = keterangan_bersih

    # Perbarui file json
    simpan_data(daftar_penyajian)

    # Kembalikan nilai sesuai tipe data method
    return True, f"Kategori Penyajian dengan ID {id_penyajian} berhasil diperbarui."


def hapus_penyajian(id_penyajian: int) -> tuple[bool, str]:
    # Validasi 1: ID harus ada di dalam daftar
    if id_penyajian not in daftar_penyajian:
        return False, f"Gagal Hapus: Kategori Penyajian dengan ID {id_penyajian} tidak ditemukan."

    # Validasi 2: Data tidak boleh dihapus jika masih dipakai di Persentase Penyajian
    from persentase_penyajian import core as core_persentase_penyajian
    for info in core_persentase_penyajian.ambil_semua_relasi().values():
        if info["id_kategori_penyajian"] == id_penyajian:
            return False, "Gagal Hapus: Kategori Penyajian masih dipakai di Persentase Penyajian."

    # Validasi 3: Data tidak boleh dihapus jika masih dipakai di Transaksi
    from transaksi import core as core_transaksi
    for info in core_transaksi.ambil_semua_transaksi().values():
        if info["id_kategori_penyajian"] == id_penyajian:
            return False, "Gagal Hapus: Kategori Penyajian masih dipakai di Transaksi."

    # Menghapus data di dictionary dengan keyword 'del'
    del daftar_penyajian[id_penyajian]

    # Perbarui file json
    simpan_data(daftar_penyajian)

    # Kembalikan nilai sesuai tipe data method
    return True, f"Kategori Penyajian ID({id_penyajian}) berhasil dihapus."