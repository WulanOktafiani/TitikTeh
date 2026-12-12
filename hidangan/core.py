import json
import os
from kategori_hidangan import core as core_kategori_hidangan


# Variable bantu untuk mendeklarasikan tipe data
tipe_rincian = dict[str, str | int | float | bool]
tipe_hidangan = dict[int, tipe_rincian]

# Konstanta nama file json dan lokasinya
FILE_JSON: str = "data/hidangan.json"


# Simpan data ke file JSON
def simpan_data(data: tipe_hidangan) -> None:

    os.makedirs(os.path.dirname(FILE_JSON), exist_ok=True)
    with open(FILE_JSON, "w", encoding="utf-8") as file:
        # Konversi dictionary ke json
        json.dump(data, file, indent=4)


# Memuat data dari file JSON
def muat_data() -> tipe_hidangan:

    # Jika file data/hidangan.json tidak ada, maka dibuatkan filenya
    if not os.path.exists(FILE_JSON):
        simpan_data({})
        return {}

    # Membuka file json
    with open(FILE_JSON, "r", encoding="utf-8") as file:
        # Konversi json ke dictionary
        data_mentah: dict[str, tipe_rincian] = json.load(file)

    hasil: tipe_hidangan = {}
    # Konversi key dari json yang awalnya str menjadi int
    for id_str in data_mentah:
        hasil[int(id_str)] = data_mentah[id_str]
    return hasil


# Variable yang berisi daftar hidangan -> dimuat dari file json
daftar_hidangan: tipe_hidangan = muat_data()


# Mengambil semua data hidangan untuk ditampilkan ke view
def ambil_semua_hidangan() -> tipe_hidangan:
    return daftar_hidangan


# Mengembalikan data hidangan tertentu ke view berdasarkan ID
def cari_hidangan_id(id_hidangan: int) -> tuple[tipe_rincian | None, str]:

    # Penyajian hasil pencarian
    if id_hidangan not in daftar_hidangan:
        return None, f"Hidangan dengan ID {id_hidangan} tidak ditemukan."
    else:
        return daftar_hidangan[id_hidangan], "Data ditemukan."


# Mengembalikan data hidangan tertentu ke view berdasarkan nama
def cari_hidangan_nama(nama_hidangan: str) -> tuple[tipe_hidangan, str]:

    hasil: tipe_hidangan = {}

    # Menghilangkan spasi lebih di awal atau akhir teks, atau baris baru yang tidak perlu
    kata_bersih: str = nama_hidangan.strip().lower()

    # Pemeriksaan input kosong
    if not kata_bersih:
        return {}, "Periksa kembali input Anda, tidak boleh kosong"

    # Pencarian hidangan berdasarkan nama
    for id in daftar_hidangan:
        info: tipe_rincian = daftar_hidangan[id]
        nama: str = str(info["nama_hidangan"])
        if kata_bersih in nama.lower():
            hasil[id] = info

    # Penyajian hasil pencarian, baik ditemukan atau tidak
    if not hasil:
        return {}, f"Hidangan dengan nama {nama_hidangan} tidak ditemukan."
    else:
        return hasil, "Data ditemukan."


# Menambahkan data hidangan baru yang diterima dari view
def tambah_hidangan(id_kategori: int, nama_hidangan: str, deskripsi: str, harga_dasar: int, recommended: bool, best_seller: bool, spicy: bool, active: bool) -> tuple[bool, str]:

    # Menghilangkan spasi lebih di awal atau akhir teks, atau baris baru yang tidak perlu
    nama_hidangan_bersih: str = nama_hidangan.strip()
    deskripsi_bersih: str = deskripsi.strip()

    # Validasi 1: Id kategori tidak boleh negatif
    if id_kategori < 0:
        return False, "Gagal Tambah: Id kategori tidak boleh negatif"
    # Validasi 2: Nama hidangan tidak boleh kosong
    if not nama_hidangan_bersih:
        return False, "Gagal Tambah: Nama hidangan tidak boleh kosong"
    # Validasi 3: Harga dasar tidak boleh negatif
    if harga_dasar < 0:
        return False, "Gagal Tambah: Harga dasar tidak boleh negatif"
    # Validasi 4: ID Kategori harus ada di data Kategori Hidangan
    hasil, _ = core_kategori_hidangan.cari_kategori_id(id_kategori)
    if hasil is None:
        return False, f"Gagal Tambah: ID Kategori dengan ID {id_kategori} tidak ditemukan"
    # Validasi 5: Data tidak boleh sama
    for info in daftar_hidangan.values():
        if str(info["nama_hidangan"]).lower() == nama_hidangan_bersih.lower():
            return False, f"Gagal Tambah: Nama Hidangan {nama_hidangan_bersih} sudah terdaftar"

    # Pemberian nilai ID secara otomatis (auto-increment)
    if not daftar_hidangan:
        id_baru : int = 1
    else:
        semua_id = daftar_hidangan.keys()
        id_terbesar : int = max(semua_id)
        id_baru : int = id_terbesar + 1

    # Data hidangan baru di tambahkan ke daftar hidangan
    daftar_hidangan[id_baru] = {"id_kategori": id_kategori, "nama_hidangan": nama_hidangan_bersih, "deskripsi": deskripsi_bersih, "harga_dasar": harga_dasar, "recommended": recommended, "best_seller": best_seller, "spicy": spicy, "active": active}

    # Perbarui file json
    simpan_data(daftar_hidangan)

    # Kembalikan nilai sesuai tipe data method
    return True, f"Hidangan {nama_hidangan_bersih} berhasil ditambahkan dengan ID {id_baru}."


# Mengubah data hidangan dari data yang diterima view
def ubah_hidangan(id_hidangan: int, id_kategori_baru: int, nama_hidangan_baru: str, deskripsi_baru: str, harga_dasar_baru: int, recommended_baru: bool, best_seller_baru: bool, spicy_baru: bool, active_baru: bool) -> tuple[bool, str]:

    # Validasi 1: ID harus ada di dalam daftar
    if id_hidangan not in daftar_hidangan:
        return False, f"Gagal Ubah: Hidangan dengan ID {id_hidangan} tidak ditemukan"

    # Menghilangkan spasi lebih di awal atau akhir teks, atau baris baru yang tidak perlu
    nama_hidangan_bersih: str = nama_hidangan_baru.strip()
    deskripsi_bersih: str = deskripsi_baru.strip()

    # Validasi 2: Id kategori tidak boleh negatif
    if id_kategori_baru < 0:
        return False, "Gagal Ubah: Id kategori tidak boleh negatif"
    # Validasi 3: Nama hidangan tidak boleh kosong
    if not nama_hidangan_bersih:
        return False, "Gagal Ubah: Nama hidangan tidak boleh kosong"
    # Validasi 4: Harga dasar tidak boleh negatif
    if harga_dasar_baru < 0:
        return False, "Gagal Ubah: Harga dasar tidak boleh negatif"
    # Validasi 5: ID Kategori harus ada di data Kategori Hidangan
    hasil, _ = core_kategori_hidangan.cari_kategori_id(id_kategori_baru)
    if hasil is None:
        return False, f"Gagal Ubah: ID Kategori dengan ID {id_kategori_baru} tidak ditemukan"
    # Validasi 6: Data tidak boleh sama dengan data lain
    for id in daftar_hidangan:
        if id != id_hidangan:
            info: tipe_rincian = daftar_hidangan[id]
            if str(info["nama_hidangan"]).lower() == nama_hidangan_bersih.lower():
                return False, f"Gagal Ubah: Nama Hidangan {nama_hidangan_bersih} sudah digunakan oleh ID {id}"

    # Simpan perubahan setelah semua validasi lolos
    daftar_hidangan[id_hidangan]["id_kategori"] = id_kategori_baru
    daftar_hidangan[id_hidangan]["nama_hidangan"] = nama_hidangan_bersih
    daftar_hidangan[id_hidangan]["deskripsi"] = deskripsi_bersih
    daftar_hidangan[id_hidangan]["harga_dasar"] = harga_dasar_baru
    daftar_hidangan[id_hidangan]["recommended"] = recommended_baru
    daftar_hidangan[id_hidangan]["best_seller"] = best_seller_baru
    daftar_hidangan[id_hidangan]["spicy"] = spicy_baru
    daftar_hidangan[id_hidangan]["active"] = active_baru

    # Perbarui file json
    simpan_data(daftar_hidangan)

    # Kembalikan nilai sesuai tipe data method
    return True, f"Hidangan dengan ID {id_hidangan} berhasil diperbarui."


def hapus_hidangan(id_hidangan: int) -> tuple[bool, str]:
    # Validasi 1: ID harus ada di dalam daftar
    if id_hidangan not in daftar_hidangan:
        return False, f"Gagal Hapus: Hidangan dengan ID {id_hidangan} tidak ditemukan."

    # Validasi 2: Data tidak boleh dihapus jika masih dipakai di Transaksi Detail
    from transaksi_detail import core as core_transaksi_detail
    for info in core_transaksi_detail.ambil_semua_detail().values():
        if info["id_hidangan"] == id_hidangan:
            return False, "Gagal Hapus: Hidangan masih dipakai di Transaksi Detail."

    # Menghapus data di dictionary dengan keyword 'del'
    del daftar_hidangan[id_hidangan]

    # Perbarui file json
    simpan_data(daftar_hidangan)

    # Kembalikan nilai sesuai tipe data method
    return True, f"Hidangan ID({id_hidangan}) berhasil dihapus."
