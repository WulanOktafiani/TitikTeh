import json
import os


# Variable bantu untuk mendeklarasikan tipe data
tipe_rincian = dict[str, str | int | float | bool]
tipe_role = dict[int, tipe_rincian]

# Konstanta nama file json dan lokasinya
FILE_JSON: str = "data/role.json"


# Simpan data ke file JSON
def simpan_data(data: tipe_role) -> None:

    os.makedirs(os.path.dirname(FILE_JSON), exist_ok=True)
    with open(FILE_JSON, "w", encoding="utf-8") as file:
        # Konversi dictionary ke json
        json.dump(data, file, indent=4)


# Memuat data dari file JSON
def muat_data() -> tipe_role:

    # Jika file data/role.json tidak ada, maka dibuatkan filenya
    if not os.path.exists(FILE_JSON):
        simpan_data({})
        return {}

    # Membuka file json
    with open(FILE_JSON, "r", encoding="utf-8") as file:
        # Konversi json ke dictionary
        data_mentah: dict[str, tipe_rincian] = json.load(file)

    hasil: tipe_role = {}
    # Konversi key dari json yang awalnya str menjadi int
    for id_str in data_mentah:
        hasil[int(id_str)] = data_mentah[id_str]
    return hasil


# Variable yang berisi daftar role -> dimuat dari file json
daftar_role: tipe_role = muat_data()


# Mengambil semua data role untuk ditampilkan ke view
def ambil_semua_role() -> tipe_role:
    return daftar_role


# Mengembalikan data role tertentu ke view berdasarkan ID
def cari_role_id(id_role: int) -> tuple[tipe_rincian | None, str]:

    # Penyajian hasil pencarian
    if id_role not in daftar_role:
        return None, f"Role dengan ID {id_role} tidak ditemukan."
    else:
        return daftar_role[id_role], "Data ditemukan."


# Mengembalikan data role tertentu ke view berdasarkan nama
def cari_role_nama(nama_role: str) -> tuple[tipe_role, str]:

    hasil: tipe_role = {}

    # Menghilangkan spasi lebih di awal atau akhir teks, atau baris baru yang tidak perlu
    kata_bersih: str = nama_role.strip().lower()

    # Pemeriksaan input kosong
    if not kata_bersih:
        return {}, "Periksa kembali input Anda, tidak boleh kosong"

    # Pencarian role berdasarkan nama
    for id in daftar_role:
        info: tipe_rincian = daftar_role[id]
        nama: str = str(info["nama_role"])
        if kata_bersih in nama.lower():
            hasil[id] = info

    # Penyajian hasil pencarian, baik ditemukan atau tidak
    if not hasil:
        return {}, f"Role dengan nama {nama_role} tidak ditemukan."
    else:
        return hasil, "Data ditemukan."


# Menambahkan data role baru yang diterima dari view
def tambah_role(nama_role: str) -> tuple[bool, str]:

    # Menghilangkan spasi lebih di awal atau akhir teks, atau baris baru yang tidak perlu
    nama_role_bersih: str = nama_role.strip()

    # Validasi 1: Nama role tidak boleh kosong
    if not nama_role_bersih:
        return False, "Gagal Tambah: Nama role tidak boleh kosong"
    # Validasi 2: Data tidak boleh sama
    for info in daftar_role.values():
        if str(info["nama_role"]).lower() == nama_role_bersih.lower():
            return False, f"Gagal Tambah: Nama Role {nama_role_bersih} sudah terdaftar"

    # Pemberian nilai ID secara otomatis (auto-increment)
    if not daftar_role:
        id_baru : int = 1
    else:
        semua_id = daftar_role.keys()
        id_terbesar : int = max(semua_id)
        id_baru : int = id_terbesar + 1

    # Data role baru di tambahkan ke daftar role
    daftar_role[id_baru] = {"nama_role": nama_role_bersih}

    # Perbarui file json
    simpan_data(daftar_role)

    # Kembalikan nilai sesuai tipe data method
    return True, f"Role {nama_role_bersih} berhasil ditambahkan dengan ID {id_baru}."


# Mengubah data role dari data yang diterima view
def ubah_role(id_role: int, nama_role_baru: str) -> tuple[bool, str]:

    # Validasi 1: ID harus ada di dalam daftar
    if id_role not in daftar_role:
        return False, f"Gagal Ubah: Role dengan ID {id_role} tidak ditemukan"

    # Menghilangkan spasi lebih di awal atau akhir teks, atau baris baru yang tidak perlu
    nama_role_bersih: str = nama_role_baru.strip()

    # Validasi 2: Nama role tidak boleh kosong
    if not nama_role_bersih:
        return False, "Gagal Ubah: Nama role tidak boleh kosong"
    # Validasi 3: Data tidak boleh sama dengan data lain
    for id in daftar_role:
        if id != id_role:
            info: tipe_rincian = daftar_role[id]
            if str(info["nama_role"]).lower() == nama_role_bersih.lower():
                return False, f"Gagal Ubah: Nama Role {nama_role_bersih} sudah digunakan oleh ID {id}"

    # Simpan perubahan setelah semua validasi lolos
    daftar_role[id_role]["nama_role"] = nama_role_bersih

    # Perbarui file json
    simpan_data(daftar_role)

    # Kembalikan nilai sesuai tipe data method
    return True, f"Role dengan ID {id_role} berhasil diperbarui."


def hapus_role(id_role: int) -> tuple[bool, str]:
    # Validasi 1: ID harus ada di dalam daftar
    if id_role not in daftar_role:
        return False, f"Gagal Hapus: Role dengan ID {id_role} tidak ditemukan."

    # Validasi 2: Data tidak boleh dihapus jika masih dipakai di User
    from user import core as core_user
    for info in core_user.ambil_semua_user().values():
        if info["id_role"] == id_role:
            return False, "Gagal Hapus: Role masih dipakai di User."

    # Menghapus data di dictionary dengan keyword 'del'
    del daftar_role[id_role]

    # Perbarui file json
    simpan_data(daftar_role)

    # Kembalikan nilai sesuai tipe data method
    return True, f"Role ID({id_role}) berhasil dihapus."
