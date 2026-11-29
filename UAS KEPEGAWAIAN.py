
pegawai = [
    {
        "id": "0001",
        "nama": "nana",
        "ttl": "Bangkalan, 12 Mei 2002",
        "jabatan": "admin",
        "username": "nana",
        "password": "nana123",
        "gaji_pokok": 5000000,
        "tunjangan": 1000000
    },
    {
        "id": "0002",
        "nama": "asep",
        "ttl": "Surabaya, 15 Juni 2004",
        "jabatan": "staff",
        "username": "asep",
        "password": "asep123",
        "gaji_pokok": 3500000,
        "tunjangan": 500000
    },
    {
        "id": "0003",
        "nama": "joko",
        "ttl": "Sidoarjo, 20 Juli 2006",
        "jabatan": "staff",
        "username": "joko",
        "password": "joko123",
        "gaji_pokok": 3000000,
        "tunjangan": 400000
    },
    {
        "id": "0004",
        "nama": "budi",
        "ttl": "Bangkalan, 10 Agustus 2003",
        "jabatan": "ob",
        "username": "budi",
        "password": "budi123",
        "gaji_pokok": 2500000,
        "tunjangan": 300000
    }
]

DAFTAR_JABATAN = {
    "1": "admin",
    "2": "staff",
    "3": "ob"
}

id_terdaftar = {data["id"] for data in pegawai}


def normalisasi(teks):
    return teks.casefold()


def rupiah(angka):
    return "Rp " + f"{angka:,}".replace(",", ".")


def hitung_gaji_bersih(data):
    return data["gaji_pokok"] + data["tunjangan"]


def input_teks(pesan):
    while True:
        teks = input(pesan)
        if teks == "":
            print("Input tidak boleh kosong!")
        else:
            return teks


def input_nama():
    while True:
        nama = input("Masukkan nama pegawai: ")
        if nama == "":
            print("Nama tidak boleh kosong!")
        elif not all(huruf.isalpha() or huruf for huruf in nama):
            print("Nama hanya boleh berisi huruf ")
        else:
            return nama


def input_ttl():
    return input_teks("Masukkan TTL (Tempat, Tanggal Lahir): ")


def input_id():
    while True:
        id_pegawai = input("Masukkan ID pegawai (4 angka): ")
        if id_pegawai == "":
            print("ID tidak boleh kosong!")
        elif not id_pegawai.isdigit():
            print("ID hanya boleh berisi angka!")
        elif len(id_pegawai) != 4:
            print("ID harus terdiri dari 4 angka!")
        elif id_pegawai in id_terdaftar:
            print("ID sudah terdaftar!")
        else:
            return id_pegawai


def input_jabatan():
    print("\nPilihan jabatan:")
    print("1. Admin")
    print("2. Staff")
    print("3. OB (Office Boy)")

    while True:
        pilihan = input("Pilih jabatan (1-3): ")
        if pilihan in DAFTAR_JABATAN:
            return DAFTAR_JABATAN[pilihan]
        print("Pilihan tidak valid! Masukkan angka 1, 2, atau 3.")


def input_angka(pesan):
    while True:
        teks = input(pesan)
        if teks == "":
            print("Input angka tidak boleh kosong!")
            continue
        try:
            angka = int(teks)
        except ValueError:
            print("Input harus berupa angka bulat!")
            continue
        if angka < 0:
            print("Angka tidak boleh negatif!")
        else:
            return angka


def cari_username(username):
    username = normalisasi(username)
    for data in pegawai:
        if normalisasi(data["username"]) == username:
            return data
    return None


def input_username(username_lama=None):
    while True:
        username = input("Buat username: ")
        if username == "":
            print("Username tidak boleh kosong!")
            continue
        if any(huruf.isspace() for huruf in username):
            print("Username tidak boleh mengandung spasi!")
            continue

        pemilik = cari_username(username)
        if pemilik is not None:
            if username_lama is not None and pemilik["username"] == username_lama:
                return normalisasi(username)
            print("Username sudah digunakan. Gunakan username lain!")
            continue
        return normalisasi(username)


def input_password():
    while True:
        password = input("Buat password (minimal 4 karakter): ")
        if password == "":
            print("Password tidak boleh kosong!")
        elif len(password) < 4:
            print("Password minimal 4 karakter!")
        else:
            return password


def input_gaji():
    while True:
        gaji_pokok = input_angka("Masukkan gaji pokok: Rp ")
        tunjangan = input_angka("Masukkan tunjangan: Rp ")
        if gaji_pokok + tunjangan == 0:
            print("Total gaji tidak boleh Rp0. Silakan masukkan ulang.")
        else:
            return gaji_pokok, tunjangan


def validasi_hierarki_gaji(daftar_pegawai, target=None,
                            jabatan_baru=None, gaji_pokok_baru=None,
                            tunjangan_baru=None, data_tambahan=None):
    daftar_uji = []

    for data in daftar_pegawai:
        salinan = data.copy()
        if target is not None and data is target:
            if jabatan_baru is not None:
                salinan["jabatan"] = jabatan_baru
            if gaji_pokok_baru is not None:
                salinan["gaji_pokok"] = gaji_pokok_baru
            if tunjangan_baru is not None:
                salinan["tunjangan"] = tunjangan_baru
        daftar_uji.append(salinan)

    if data_tambahan is not None:
        daftar_uji.append(data_tambahan.copy())

    admin = [hitung_gaji_bersih(d) for d in daftar_uji
             if d["jabatan"] == "admin"]
    staff = [hitung_gaji_bersih(d) for d in daftar_uji
             if d["jabatan"] == "staff"]
    ob = [hitung_gaji_bersih(d) for d in daftar_uji
          if d["jabatan"] == "ob"]

    if staff and not admin:
        return False, "Tidak bisa: sistem harus memiliki minimal satu Admin."

    if ob and not staff:
        return False, "Tidak bisa: harus ada minimal satu Staff sebelum memiliki OB."

    if admin and staff:
        batas_admin = min(admin)
        for gaji in staff:
            if gaji > batas_admin:
                return False, (
                    "Tidak bisa: gaji Staff tidak boleh melebihi "
                    f"gaji Admin terendah ({rupiah(batas_admin)})."
                )

    if staff and ob:
        batas_staff = min(staff)
        for gaji in ob:
            if gaji > batas_staff:
                return False, (
                    "Tidak bisa: gaji OB tidak boleh melebihi "
                    f"gaji Staff terendah ({rupiah(batas_staff)})."
                )

    return True, "Aturan penggajian terpenuhi."


def login():

    print("\n==== sistem penggajian karyawan =====")
    print("\n    LOGIN SISTEM     ")
    while True:
        username = input("Username: ")
        password = input("Password: ")

        if username == "":
            print("Username tidak boleh kosong!")
            continue
        if password == "":
            print("Password tidak boleh kosong!")
            continue

        data = cari_username(username)
        if data is not None and data["password"] == password:
            print("\nLogin berhasil!")
            print("Selamat datang,", data["nama"])
            print("Role:", data["jabatan"].title())
            return data

        print("Username atau password salah!")


def tambah_pegawai():
    print("\n=== TAMBAH DATA KARYAWAN ===")
    id_pegawai = input_id()
    nama = input_nama()
    ttl = input_ttl()
    jabatan = input_jabatan()

    print("\n=== BUAT AKUN LOGIN KARYAWAN ===")
    username = input_username()
    password = input_password()
    gaji_pokok, tunjangan = input_gaji()

    data_baru = {
        "id": id_pegawai,
        "nama": nama,
        "ttl": ttl,
        "jabatan": jabatan,
        "username": username,
        "password": password,
        "gaji_pokok": gaji_pokok,
        "tunjangan": tunjangan
    }

    valid, pesan = validasi_hierarki_gaji(pegawai, data_tambahan=data_baru)
    if not valid:
        print(pesan)
        print("Data karyawan tidak jadi ditambahkan.")
        return

    pegawai.append(data_baru)
    id_terdaftar.add(id_pegawai)
    print("\nData karyawan dan akun login berhasil ditambahkan!")


def tampilkan_semua_pegawai():
    print("\n=== DAFTAR SELURUH KARYAWAN ===")
    if not pegawai:
        print("Belum ada data karyawan!")
        return

    for data in pegawai:
        print("--------------------------------")
        print("ID Pegawai  :", data["id"])
        print("Nama        :", data["nama"])
        print("TTL         :", data["ttl"])
        print("Role        :", data["jabatan"].title())
        print("Username    :", data["username"])
        print("Gaji Pokok  :", rupiah(data["gaji_pokok"]))
        print("Tunjangan   :", rupiah(data["tunjangan"]))
        print("Gaji Bersih :", rupiah(hitung_gaji_bersih(data)))
    print("--------------------------------")


def cari_pegawai_berdasarkan_id(id_cari):
    for data in pegawai:
        if data["id"] == id_cari:
            return data
    return None


def ubah_pegawai():
    print("\n=== UBAH DATA KARYAWAN ===")
    id_cari = input_teks("Masukkan ID karyawan: ")

    if len(id_cari) != 4 or not id_cari.isdigit():
        print("ID harus terdiri dari 4 angka!")
        return

    data = cari_pegawai_berdasarkan_id(id_cari)
    if data is None:
        print("Data karyawan tidak ditemukan!")
        return

    while True:
        print("\nData yang ingin diubah:")
        print("1. Nama")
        print("2. TTL")
        print("3. Role/Jabatan")
        print("4. Gaji pokok")
        print("5. Tunjangan")
        print("6. Username")
        print("7. Password")
        print("8. Kembali")

        pilihan = input("Pilih perubahan (1-8): ")

        if pilihan == "1":
            data["nama"] = input_nama()
            print("Nama berhasil diubah!")

        elif pilihan == "2":
            data["ttl"] = input_ttl()
            print("TTL berhasil diubah!")

        elif pilihan == "3":
            role_baru = input_jabatan()

            jumlah_admin = sum(1 for item in pegawai
                               if item["jabatan"] == "admin")
            if (data["jabatan"] == "admin"
                    and role_baru != "admin"
                    and jumlah_admin <= 1):
                print("Role tidak dapat diubah. Sistem harus memiliki minimal satu Admin.")
                continue

            valid, pesan = validasi_hierarki_gaji(
                pegawai, target=data, jabatan_baru=role_baru
            )
            if valid:
                data["jabatan"] = role_baru
                print("Role berhasil diubah!")
            else:
                print(pesan)
                print("Role tidak jadi diubah.")

        elif pilihan == "4":
            nilai_baru = input_angka("Masukkan gaji pokok baru: Rp ")
            valid, pesan = validasi_hierarki_gaji(
                pegawai, target=data, gaji_pokok_baru=nilai_baru
            )
            if valid:
                data["gaji_pokok"] = nilai_baru
                print("Gaji pokok berhasil diubah!")
            else:
                print(pesan)
                print("Gaji pokok tidak jadi diubah.")

        elif pilihan == "5":
            nilai_baru = input_angka("Masukkan tunjangan baru: Rp ")
            valid, pesan = validasi_hierarki_gaji(
                pegawai, target=data, tunjangan_baru=nilai_baru
            )
            if valid:
                data["tunjangan"] = nilai_baru
                print("Tunjangan berhasil diubah!")
            else:
                print(pesan)
                print("Tunjangan tidak jadi diubah.")

        elif pilihan == "6":
            data["username"] = input_username(data["username"])
            print("Username berhasil diubah!")

        elif pilihan == "7":
            data["password"] = input_password()
            print("Password berhasil diubah!")

        elif pilihan == "8":
            print("Kembali ke menu admin.")
            break
        else:
            print("Pilihan tidak tersedia! Masukkan angka 1-8.")


def hapus_pegawai():
    print("\n=== HAPUS DATA KARYAWAN ===")
    id_cari = input_teks("Masukkan ID karyawan: ")

    if len(id_cari) != 4 or not id_cari.isdigit():
        print("ID harus terdiri dari 4 angka!")
        return

    data = cari_pegawai_berdasarkan_id(id_cari)
    if data is None:
        print("Data karyawan tidak ditemukan!")
        return

    print("Nama :", data["nama"])
    konfirmasi = normalisasi(input("Yakin ingin menghapus? (y/n): "))

    if konfirmasi == "y":
        if data["jabatan"] == "admin":
            jumlah_admin = sum(1 for item in pegawai
                               if item["jabatan"] == "admin")
            if jumlah_admin <= 1:
                print("Admin terakhir tidak dapat dihapus!")
                return

        daftar_sisa = [item for item in pegawai if item is not data]
        valid, pesan = validasi_hierarki_gaji(daftar_sisa)
        if not valid:
            print(pesan)
            print("Pegawai tidak jadi dihapus karena aturan gaji akan dilanggar.")
            return

        pegawai.remove(data)
        id_terdaftar.remove(id_cari)
        print("Data karyawan berhasil dihapus!")
    elif konfirmasi == "n":
        print("Penghapusan dibatalkan.")
    else:
        print("Konfirmasi tidak valid! Masukkan y atau n.")


def data_saya(id_pegawai):
    data = cari_pegawai_berdasarkan_id(id_pegawai)
    if data is not None:
        print("\n=== DATA SAYA ===")
        print("ID Pegawai  :", data["id"])
        print("Nama        :", data["nama"])
        print("TTL         :", data["ttl"])
        print("Role        :", data["jabatan"].title())
        print("Gaji Pokok  :", rupiah(data["gaji_pokok"]))
        print("Tunjangan   :", rupiah(data["tunjangan"]))
        print("Gaji Bersih :", rupiah(hitung_gaji_bersih(data)))
    else:
        print("Data karyawan tidak ditemukan!")


def cetak_slip(data):
    print("\n========== SLIP GAJI ==========")
    print("ID Pegawai  :", data["id"])
    print("Nama        :", data["nama"])
    print("Role        :", data["jabatan"].title())
    print("--------------------------------")
    print("Gaji Pokok  :", rupiah(data["gaji_pokok"]))
    print("Tunjangan   :", rupiah(data["tunjangan"]))
    print("--------------------------------")
    print("Gaji Bersih :", rupiah(hitung_gaji_bersih(data)))


def tampilkan_slip_gaji():
    print("\n=== CETAK SLIP GAJI ===")
    id_cari = input_teks("Masukkan ID karyawan: ")
    if len(id_cari) != 4 or not id_cari.isdigit():
        print("ID harus terdiri dari 4 angka!")
        return

    data = cari_pegawai_berdasarkan_id(id_cari)
    if data is not None:
        cetak_slip(data)
    else:
        print("Data karyawan tidak ditemukan!")


def slip_gaji_saya(id_pegawai):
    data = cari_pegawai_berdasarkan_id(id_pegawai)
    if data is not None:
        cetak_slip(data)
    else:
        print("Data karyawan tidak ditemukan!")


def menu_admin():
    while True:
        print("\n==== MENU ADMIN ====")
        print("1. Tambah karyawan (Create)")
        print("2. Tampilkan karyawan (Read)")
        print("3. Ubah data karyawan (Update)")
        print("4. Hapus karyawan (Delete)")
        print("5. Lihat slip gaji")
        print("6. Logout")

        pilihan = input("Pilih menu (1-6): ")
        if pilihan == "1":
            tambah_pegawai()
        elif pilihan == "2":
            tampilkan_semua_pegawai()
        elif pilihan == "3":
            ubah_pegawai()
        elif pilihan == "4":
            hapus_pegawai()
        elif pilihan == "5":
            tampilkan_slip_gaji()
        elif pilihan == "6":
            print("Berhasil logout!")
            break
        else:
            print("Pilihan tidak tersedia! Masukkan angka 1-6.")


def menu_staff(id_pegawai):
    while True:
        print("\n========== MENU STAFF ==========")
        print("1. Lihat data saya")
        print("2. Lihat slip gaji saya")
        print("3. Logout")

        pilihan = input("Pilih menu (1-3): ")
        if pilihan == "1":
            data_saya(id_pegawai)
        elif pilihan == "2":
            slip_gaji_saya(id_pegawai)
        elif pilihan == "3":
            print("Berhasil logout!")
            break
        else:
            print("Pilihan tidak tersedia! Masukkan angka 1-3.")


def menu_ob(id_pegawai):
    while True:
        print("\n========== MENU OB (OFFICE BOY) ==========")
        print("1. Lihat data saya")
        print("2. Lihat slip gaji saya")
        print("3. Logout")

        pilihan = input("Pilih menu (1-3): ")
        if pilihan == "1":
            data_saya(id_pegawai)
        elif pilihan == "2":
            slip_gaji_saya(id_pegawai)
        elif pilihan == "3":
            print("Berhasil logout!")
            break
        else:
            print("Pilihan tidak tersedia! Masukkan angka 1-3.")


def menu_utama():
    while True:
        pengguna = login()

        if pengguna["jabatan"] == "admin":
            menu_admin()
        elif pengguna["jabatan"] == "staff":
            menu_staff(pengguna["id"])
        elif pengguna["jabatan"] == "ob":
            menu_ob(pengguna["id"])


if __name__ == "__main__":
    menu_utama()
