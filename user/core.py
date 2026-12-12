import json
import os
from role import core as core_role


# Variable bantu untuk mendeklarasikan tipe data
tipe_rincian = dict[str, str | int | float | bool]
tipe_user = dict[int, tipe_rincian]

# Konstanta nama file json dan lokasinya
FILE_JSON: str = "data/user.json"


# Simpan data ke file JSON
def simpan_data(data: tipe_user) -> None:

    os.makedirs(os.path.dirname(FILE_JSON), exist_ok=True)
    with open(FILE_JSON, "w", encoding="utf-8") as file:
        # Konversi dictionary ke json
        json.dump(data, file, indent=4)


# Memuat data dari file JSON
def muat_data() -> tipe_user:

    # Jika file data/user.json tidak ada, maka dibuatkan filenya
    if not os.path.exists(FILE_JSON):
        simpan_data({})
        return {}

    # Membuka file json
    with open(FILE_JSON, "r", encoding="utf-8") as file:
        # Konversi json ke dictionary
        data_mentah: dict[str, tipe_rincian] = json.load(file)

    hasil: tipe_user = {}
    # Konversi key dari json yang awalnya str menjadi int
    for id_str in data_mentah:
        hasil[int(id_str)] = data_mentah[id_str]
    return hasil


# Variable yang berisi daftar user -> dimuat dari file json
daftar_user: tipe_user = muat_data()


# Mengambil semua data user untuk ditampilkan ke view
def ambil_semua_user() -> tipe_user:
    return daftar_user


# Mengembalikan data user tertentu ke view berdasarkan ID
def cari_user_id(id_user: int) -> tuple[tipe_rincian | None, str]:

    # Penyajian hasil pencarian
    if id_user not in daftar_user:
        return None, f"User dengan ID {id_user} tidak ditemukan."
    else:
        return daftar_user[id_user], "Data ditemukan."


# Mengembalikan data user tertentu ke view berdasarkan nama
def cari_user_nama(nama_user: str) -> tuple[tipe_user, str]:

    hasil: tipe_user = {}

    # Menghilangkan spasi lebih di awal atau akhir teks, atau baris baru yang tidak perlu
    kata_bersih: str = nama_user.strip().lower()

    # Pemeriksaan input kosong
    if not kata_bersih:
        return {}, "Periksa kembali input Anda, tidak boleh kosong"

    # Pencarian user berdasarkan nama
    for id in daftar_user:
        info: tipe_rincian = daftar_user[id]
        nama: str = str(info["nama"])
        if kata_bersih in nama.lower():
            hasil[id] = info

    # Penyajian hasil pencarian, baik ditemukan atau tidak
    if not hasil:
        return {}, f"User dengan nama {nama_user} tidak ditemukan."
    else:
        return hasil, "Data ditemukan."


# Menambahkan data user baru yang diterima dari view
def tambah_user(id_role: int, username: str, password: str, nama: str) -> tuple[bool, str]:

    # Menghilangkan spasi lebih di awal atau akhir teks, atau baris baru yang tidak perlu
    username_bersih: str = username.strip()
    password_bersih: str = password.strip()
    nama_bersih: str = nama.strip()

    # Validasi 1: Id role tidak boleh negatif
    if id_role < 0:
        return False, "Gagal Tambah: Id role tidak boleh negatif"
    # Validasi 2: Username tidak boleh kosong
    if not username_bersih:
        return False, "Gagal Tambah: Username tidak boleh kosong"
    # Validasi 3: Password tidak boleh kosong
    if not password_bersih:
        return False, "Gagal Tambah: Password tidak boleh kosong"
    # Validasi 4: Nama tidak boleh kosong
    if not nama_bersih:
        return False, "Gagal Tambah: Nama tidak boleh kosong"
    # Validasi 5: ID Role harus ada di data Role
    hasil, _ = core_role.cari_role_id(id_role)
    if hasil is None:
        return False, f"Gagal Tambah: ID Role dengan ID {id_role} tidak ditemukan"
    # Validasi 6: Data tidak boleh sama
    for info in daftar_user.values():
        if str(info["username"]).lower() == username_bersih.lower():
            return False, f"Gagal Tambah: Username {username_bersih} sudah terdaftar"

    # Pemberian nilai ID secara otomatis (auto-increment)
    if not daftar_user:
        id_baru : int = 1
    else:
        semua_id = daftar_user.keys()
        id_terbesar : int = max(semua_id)
        id_baru : int = id_terbesar + 1

    # Data user baru di tambahkan ke daftar user
    daftar_user[id_baru] = {"id_role": id_role, "username": username_bersih, "password": password_bersih, "nama": nama_bersih}

    # Perbarui file json
    simpan_data(daftar_user)

    # Kembalikan nilai sesuai tipe data method
    return True, f"User {username_bersih} berhasil ditambahkan dengan ID {id_baru}."


# Mengubah data user dari data yang diterima view
def ubah_user(id_user: int, id_role_baru: int, username_baru: str, password_baru: str, nama_baru: str) -> tuple[bool, str]:

    # Validasi 1: ID harus ada di dalam daftar
    if id_user not in daftar_user:
        return False, f"Gagal Ubah: User dengan ID {id_user} tidak ditemukan"

    # Menghilangkan spasi lebih di awal atau akhir teks, atau baris baru yang tidak perlu
    username_bersih: str = username_baru.strip()
    password_bersih: str = password_baru.strip()
    nama_bersih: str = nama_baru.strip()

    # Validasi 2: Id role tidak boleh negatif
    if id_role_baru < 0:
        return False, "Gagal Ubah: Id role tidak boleh negatif"
    # Validasi 3: Username tidak boleh kosong
    if not username_bersih:
        return False, "Gagal Ubah: Username tidak boleh kosong"
    # Validasi 4: Password tidak boleh kosong
    if not password_bersih:
        return False, "Gagal Ubah: Password tidak boleh kosong"
    # Validasi 5: Nama tidak boleh kosong
    if not nama_bersih:
        return False, "Gagal Ubah: Nama tidak boleh kosong"
    # Validasi 6: ID Role harus ada di data Role
    hasil, _ = core_role.cari_role_id(id_role_baru)
    if hasil is None:
        return False, f"Gagal Ubah: ID Role dengan ID {id_role_baru} tidak ditemukan"
    # Validasi 7: Data tidak boleh sama dengan data lain
    for id in daftar_user:
        if id != id_user:
            info: tipe_rincian = daftar_user[id]
            if str(info["username"]).lower() == username_bersih.lower():
                return False, f"Gagal Ubah: Username {username_bersih} sudah digunakan oleh ID {id}"

    # Simpan perubahan setelah semua validasi lolos
    daftar_user[id_user]["id_role"] = id_role_baru
    daftar_user[id_user]["username"] = username_bersih
    daftar_user[id_user]["password"] = password_bersih
    daftar_user[id_user]["nama"] = nama_bersih

    # Perbarui file json
    simpan_data(daftar_user)

    # Kembalikan nilai sesuai tipe data method
    return True, f"User dengan ID {id_user} berhasil diperbarui."


def hapus_user(id_user: int) -> tuple[bool, str]:
    # Validasi 1: ID harus ada di dalam daftar
    if id_user not in daftar_user:
        return False, f"Gagal Hapus: User dengan ID {id_user} tidak ditemukan."

    # Validasi 2: Data tidak boleh dihapus jika masih dipakai di Transaksi
    from transaksi import core as core_transaksi
    for info in core_transaksi.ambil_semua_transaksi().values():
        if info["id_user"] == id_user:
            return False, "Gagal Hapus: User masih dipakai di Transaksi."

    # Menghapus data di dictionary dengan keyword 'del'
    del daftar_user[id_user]

    # Perbarui file json
    simpan_data(daftar_user)

    # Kembalikan nilai sesuai tipe data method
    return True, f"User ID({id_user}) berhasil dihapus."
