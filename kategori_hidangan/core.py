import json
import os


# Variable bantu untuk mendeklarasikan tipe data
tipe_rincian = dict[str, str | bool]
tipe_kategori = dict[int, tipe_rincian]

# Konstanta nama file json dan lokasinya
FILE_JSON: str = "data/kategori.json"


# Simpan data ke file JSON
def simpan_data(data: tipe_kategori) -> None:

    os.makedirs(os.path.dirname(FILE_JSON), exist_ok=True)
    with open(FILE_JSON, "w", encoding="utf-8") as file:
        # Konversi dictionary ke json
        json.dump(data, file, indent=4)


# Memuat data dari file JSON
def muat_data() -> tipe_kategori:

    # Jika file data/kategori.json tidak ada, maka dibuatkan filenya
    if not os.path.exists(FILE_JSON):
        simpan_data({})
        return {}

    # Membuka file json
    with open(FILE_JSON, "r", encoding="utf-8") as file:
        # Konversi json ke dictionary
        data_mentah: dict[str, tipe_rincian] = json.load(file)

    hasil: tipe_kategori = {}
    # Konversi key dari json yang awalnya str menjadi int
    for id_str in data_mentah:
        hasil[int(id_str)] = data_mentah[id_str]
    return hasil


# Variable yang berisi daftar kategori -> dimuat dari file json
daftar_kategori: tipe_kategori = muat_data()


# Mengambil semua data kategori untuk ditampilkan ke view
def ambil_semua_kategori() -> tipe_kategori:
    return daftar_kategori


# Mengembalikan data kategori tertentu ke view berdasarkan ID
def cari_kategori_id(id_kategori: int) -> tuple[tipe_rincian | None, str]:

    # Penyajian hasil pencarian
    if id_kategori not in daftar_kategori:
        return None, f"Kategori dengan ID {id_kategori} tidak ditemukan."
    else:
        return daftar_kategori[id_kategori], "Data ditemukan."


# Mengembalikan data kategori tertentu ke view berdasarkan nama
def cari_kategori_nama(nama_kategori: str) -> tuple[tipe_kategori, str]:

    hasil: tipe_kategori = {}

    # Menghilangkan spasi lebih di awal atau akhir teks, atau baris baru yang tidak perlu
    kata_bersih: str = nama_kategori.strip().lower()

    # Pemeriksaan input kosong
    if not kata_bersih:
        return {}, f"Periksa kembali input Anda, tidak boleh kosong"

    # Pencarian kategori berdasarkan nama
    for id in daftar_kategori:
        info: tipe_rincian = daftar_kategori[id]
        nama: str = str(info["nama_kategori"])
        if kata_bersih in nama.lower():
            hasil[id] = info

    # Penyajian hasil pencarian, baik ditemukan atau tidak
    if not hasil:
        return {}, f"Kategori dengan nama {nama_kategori} tidak ditemukan."
    else:
        return hasil, "Data ditemukan."


# Menambahkan data kategori baru yang diterima dari view
def tambah_kategori(nama_kategori: str, is_hidangan: bool) -> tuple[bool, str]:
    
    # Menghilangkan spasi lebih di awal atau akhir teks, atau baris baru yang tidak perlu
    nama_bersih: str = nama_kategori.strip()

    # Validasi 1: Nama kategori tidak boleh kosong
    if not nama_bersih:
        return False, "Gagal Tambah: Nama kategori tidak boleh kosong"

    # Validasi 2: Nama kategori tidak boleh sama
    for info in daftar_kategori.values():
        nama_ada : str = str(info["nama_kategori"]).lower()
        if nama_ada == nama_bersih.lower():
            return False, f"Gagal Tambah: Kategori {nama_bersih} sudah terdaftar"

    # Pemberian nilai ID secara otomatis (auto-increment)
    if not daftar_kategori:
        id_baru : int = 1
    else:
        semua_id = daftar_kategori.keys()
        id_terbesar : int = max(semua_id)
        id_baru : int = id_terbesar + 1

    # Data kategori baru di tambahkan ke daftar kategori
    daftar_kategori[id_baru] = {
        "nama_kategori": nama_kategori,
        "is_hidangan": is_hidangan,
    }

    # Perbarui file json
    simpan_data(daftar_kategori)

    # Kembalikan nilai sesuai tipe data method
    return True, f"Kategori {nama_kategori} berhasil ditambahkan dengan ID {id_baru}."


# Mengubah data kategori dari data yang diterima view
def ubah_kategori(id_kategori: int, nama_baru: str, is_hidangan_baru: bool) -> tuple[bool, str]:

    # Validasi 1: ID harus ada di dalam daftar
    if id_kategori not in daftar_kategori:
        return False, f"Gagal Ubah: Kategori dengan ID {id_kategori} tidak ditemukan"

    # Menghilangkan spasi lebih di awal atau akhir teks, atau baris baru yang tidak perlu
    nama_bersih: str = nama_baru.strip()

    # Validasi 2: Nama baru tidak boleh kosong
    if not nama_bersih:
        return False, "Gagal Ubah: Nama kategori tidak boleh kosong."

    # Validasi 3: Periksa apakah nama baru sudah dipakai
    for id in daftar_kategori:
        if id != id_kategori:
            info : tipe_rincian = daftar_kategori[id]
            nama_ada : str = str(info["nama_kategori"]).lower()
            if nama_ada == nama_bersih.lower():
                return False, f"Gagal Ubah: Nama {nama_bersih} sudah digunakan oleh kategori ID {id}"

    # Simpan perubahan setelah semua validasi lolos
    daftar_kategori[id_kategori]["nama_kategori"] = nama_bersih
    daftar_kategori[id_kategori]["is_hidangan"] = is_hidangan_baru

    # Perbarui file json
    simpan_data(daftar_kategori)

    # Kembalikan nilai sesuai tipe data method
    return True, f"Kategori dengan ID {id_kategori} berhasil diperbarui."


def hapus_kategori(id_kategori: int) -> tuple[bool, str]:
    # Validasi: ID harus ada di dalam daftar
    if id_kategori not in daftar_kategori:
        return False, f"Gagal Hapus: Kategori dengan ID {id_kategori} tidak ditemukan."

    # Menghapus data di dictionary dengan keyword 'del'
    nama_terhapus : str = str(daftar_kategori[id_kategori]["nama_kategori"])
    del daftar_kategori[id_kategori]

    # Perbarui file json
    simpan_data(daftar_kategori)

    # Kembalikan nilai sesuai tipe data method
    return True, f"Kategori {nama_terhapus} ID({id_kategori}) berhasil dihapus."