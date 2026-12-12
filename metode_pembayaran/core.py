import json
import os


# Variable bantu untuk mendeklarasikan tipe data
tipe_rincian = dict[str, str | int | float | bool]
tipe_metode = dict[int, tipe_rincian]

# Konstanta nama file json dan lokasinya
FILE_JSON: str = "data/metode_pembayaran.json"


# Simpan data ke file JSON
def simpan_data(data: tipe_metode) -> None:

    os.makedirs(os.path.dirname(FILE_JSON), exist_ok=True)
    with open(FILE_JSON, "w", encoding="utf-8") as file:
        # Konversi dictionary ke json
        json.dump(data, file, indent=4)


# Memuat data dari file JSON
def muat_data() -> tipe_metode:

    # Jika file data/metode_pembayaran.json tidak ada, maka dibuatkan filenya
    if not os.path.exists(FILE_JSON):
        simpan_data({})
        return {}

    # Membuka file json
    with open(FILE_JSON, "r", encoding="utf-8") as file:
        # Konversi json ke dictionary
        data_mentah: dict[str, tipe_rincian] = json.load(file)

    hasil: tipe_metode = {}
    # Konversi key dari json yang awalnya str menjadi int
    for id_str in data_mentah:
        hasil[int(id_str)] = data_mentah[id_str]
    return hasil


# Variable yang berisi daftar metode -> dimuat dari file json
daftar_metode: tipe_metode = muat_data()


# Mengambil semua data metode untuk ditampilkan ke view
def ambil_semua_metode() -> tipe_metode:
    return daftar_metode


# Mengembalikan data metode tertentu ke view berdasarkan ID
def cari_metode_id(id_metode: int) -> tuple[tipe_rincian | None, str]:

    # Penyajian hasil pencarian
    if id_metode not in daftar_metode:
        return None, f"Metode Pembayaran dengan ID {id_metode} tidak ditemukan."
    else:
        return daftar_metode[id_metode], "Data ditemukan."


# Mengembalikan data metode tertentu ke view berdasarkan nama
def cari_metode_nama(nama_metode: str) -> tuple[tipe_metode, str]:

    hasil: tipe_metode = {}

    # Menghilangkan spasi lebih di awal atau akhir teks, atau baris baru yang tidak perlu
    kata_bersih: str = nama_metode.strip().lower()

    # Pemeriksaan input kosong
    if not kata_bersih:
        return {}, "Periksa kembali input Anda, tidak boleh kosong"

    # Pencarian metode berdasarkan nama
    for id in daftar_metode:
        info: tipe_rincian = daftar_metode[id]
        nama: str = str(info["keterangan"])
        if kata_bersih in nama.lower():
            hasil[id] = info

    # Penyajian hasil pencarian, baik ditemukan atau tidak
    if not hasil:
        return {}, f"Metode Pembayaran dengan nama {nama_metode} tidak ditemukan."
    else:
        return hasil, "Data ditemukan."


# Menambahkan data metode baru yang diterima dari view
def tambah_metode(keterangan: str, beban_persen: float) -> tuple[bool, str]:

    # Menghilangkan spasi lebih di awal atau akhir teks, atau baris baru yang tidak perlu
    keterangan_bersih: str = keterangan.strip()

    # Validasi 1: Keterangan tidak boleh kosong
    if not keterangan_bersih:
        return False, "Gagal Tambah: Keterangan tidak boleh kosong"
    # Validasi 2: Beban persen tidak boleh negatif
    if beban_persen < 0:
        return False, "Gagal Tambah: Beban persen tidak boleh negatif"
    # Validasi 3: Beban persen tidak boleh lebih dari 100
    if beban_persen > 100:
        return False, "Gagal Tambah: Beban persen tidak boleh lebih dari 100"
    # Validasi 4: Data tidak boleh sama
    for info in daftar_metode.values():
        if str(info["keterangan"]).lower() == keterangan_bersih.lower():
            return False, f"Gagal Tambah: Keterangan {keterangan_bersih} sudah terdaftar"

    # Pemberian nilai ID secara otomatis (auto-increment)
    if not daftar_metode:
        id_baru : int = 1
    else:
        semua_id = daftar_metode.keys()
        id_terbesar : int = max(semua_id)
        id_baru : int = id_terbesar + 1

    # Data metode baru di tambahkan ke daftar metode
    daftar_metode[id_baru] = {"keterangan": keterangan_bersih, "beban_persen": beban_persen}

    # Perbarui file json
    simpan_data(daftar_metode)

    # Kembalikan nilai sesuai tipe data method
    return True, f"Metode Pembayaran {keterangan_bersih} berhasil ditambahkan dengan ID {id_baru}."


# Mengubah data metode dari data yang diterima view
def ubah_metode(id_metode: int, keterangan_baru: str, beban_persen_baru: float) -> tuple[bool, str]:

    # Validasi 1: ID harus ada di dalam daftar
    if id_metode not in daftar_metode:
        return False, f"Gagal Ubah: Metode Pembayaran dengan ID {id_metode} tidak ditemukan"

    # Menghilangkan spasi lebih di awal atau akhir teks, atau baris baru yang tidak perlu
    keterangan_bersih: str = keterangan_baru.strip()

    # Validasi 2: Keterangan tidak boleh kosong
    if not keterangan_bersih:
        return False, "Gagal Ubah: Keterangan tidak boleh kosong"
    # Validasi 3: Beban persen tidak boleh negatif
    if beban_persen_baru < 0:
        return False, "Gagal Ubah: Beban persen tidak boleh negatif"
    # Validasi 4: Beban persen tidak boleh lebih dari 100
    if beban_persen_baru > 100:
        return False, "Gagal Ubah: Beban persen tidak boleh lebih dari 100"
    # Validasi 5: Data tidak boleh sama dengan data lain
    for id in daftar_metode:
        if id != id_metode:
            info: tipe_rincian = daftar_metode[id]
            if str(info["keterangan"]).lower() == keterangan_bersih.lower():
                return False, f"Gagal Ubah: Keterangan {keterangan_bersih} sudah digunakan oleh ID {id}"

    # Simpan perubahan setelah semua validasi lolos
    daftar_metode[id_metode]["keterangan"] = keterangan_bersih
    daftar_metode[id_metode]["beban_persen"] = beban_persen_baru

    # Perbarui file json
    simpan_data(daftar_metode)

    # Kembalikan nilai sesuai tipe data method
    return True, f"Metode Pembayaran dengan ID {id_metode} berhasil diperbarui."


def hapus_metode(id_metode: int) -> tuple[bool, str]:
    # Validasi 1: ID harus ada di dalam daftar
    if id_metode not in daftar_metode:
        return False, f"Gagal Hapus: Metode Pembayaran dengan ID {id_metode} tidak ditemukan."

    # Validasi 2: Data tidak boleh dihapus jika masih dipakai di Transaksi
    from transaksi import core as core_transaksi
    for info in core_transaksi.ambil_semua_transaksi().values():
        if info["id_metode_pembayaran"] == id_metode:
            return False, "Gagal Hapus: Metode Pembayaran masih dipakai di Transaksi."

    # Menghapus data di dictionary dengan keyword 'del'
    del daftar_metode[id_metode]

    # Perbarui file json
    simpan_data(daftar_metode)

    # Kembalikan nilai sesuai tipe data method
    return True, f"Metode Pembayaran ID({id_metode}) berhasil dihapus."