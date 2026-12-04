denda = 2000
maks_hari = 7
pass_admin = "3456"

buku = [
    {"id": 1, "judul": "Laskar Pelangi", "status": "Tersedia"},
    {"id": 2, "judul": "Bumi Manusia", "status": "Tersedia"},
    {"id": 3, "judul": "Filosofi Teras", "status": "Dipinjam"},
    {"id": 4, "judul": "Negeri 5 Menara", "status": "Tersedia"},
    {"id": 5, "judul": "Pulang", "status": "Tersedia"},
    {"id": 6, "judul": "Atomic Habits", "status": "Tersedia"},
    {"id": 7, "judul": "Clean Code", "status": "Dipinjam"},
    {"id": 8, "judul": "Laut Bercerita", "status": "Tersedia"},
    {"id": 9, "judul": "Cantik Itu Luka", "status": "Tersedia"},
    {"id": 10, "judul": "Madilog", "status": "Tersedia"},
]


def header():
    print("===============================")
    print("    PERPUSTAKAAN SEDERHANA     ")
    print("===============================")
    print("Login: admin / member")
    print("===============================")


def masuk():
    header()
    peran = input("Masuk sebagai (admin/member): ").strip().lower()

    if peran == "admin":
        sandi = input("Password admin: ")
        if sandi == pass_admin:
            print("Halo, Admin.")
            return "admin", "Admin"
        print("Password admin salah.")
        return None, None

    if peran == "member":
        nama = input("Nama kamu: ").strip()
        if nama == "":
            print("Nama wajib diisi.")
            return None, None

        while True:
            sandi = input("Buat/masukkan password member (bebas, selain 3456): ").strip()
            if sandi == "":
                print("Password member tidak boleh kosong.")
            elif sandi == pass_admin:
                print("Password member tidak boleh sama dengan password admin (3456)!")
            else:
                print(f"Halo, {nama}.")
                return "member", nama

    print("Pilihan masuk tidak ada.")
    return None, None


def lihat():
    print("\nDaftar Buku:")
    for item in buku:
        print(f"{item['id']}. {item['judul']} - {item['status']}")


def tambah():
    judul_baru = input("Judul buku: ").strip()
    if judul_baru == "":
        print("Judul tidak boleh kosong.")
        return
    id_baru = len(buku) + 1
    buku.append({"id": id_baru, "judul": judul_baru, "status": "Tersedia"})
    print("Data buku masuk.")


def pinjam():
    lihat()
    try:
        kode = int(input("ID buku yang dipinjam: "))
    except ValueError:
        print("Harus angka.")
        return

    for item in buku:
        if item["id"] == kode:
            if item["status"] == "Tersedia":
                item["status"] = "Dipinjam"
                print(f"Berhasil pinjam: {item['judul']}")
            else:
                print("Buku lagi dipinjam.")
            return
    print("ID tidak ketemu.")


def kembali():
    try:
        kode = int(input("ID buku yang dikembalikan: "))
    except ValueError:
        print("Harus angka.")
        return

    for item in buku:
        if item["id"] == kode and item["status"] == "Dipinjam":
            try:
                hari = int(input("Lama pinjam (hari): "))
            except ValueError:
                print("Harus angka.")
                return
            item["status"] = "Tersedia"
            if hari > maks_hari:
                telat = hari - maks_hari
                bayar = telat * denda
                print(f"Telat {telat} hari, denda Rp{bayar}")
            else:
                print("Aman, tepat waktu.")
            return
    print("Buku tidak ditemukan atau belum dipinjam.")


def mulai():
    peran, nama = masuk()
    if peran is None:
        return

    while True:
        print(f"\n[{nama}]")
        if peran == "admin":
            print("1. Lihat | 2. Tambah | 3. Pinjam | 4. Kembali | 5. Keluar")
        else:
            print("1. Lihat | 3. Pinjam | 4. Kembali | 5. Keluar")

        pilih = input("Pilih: ").strip()
        if pilih == "1":
            lihat()
        elif pilih == "2" and peran == "admin":
            tambah()
        elif pilih == "3":
            pinjam()
        elif pilih == "4":
            kembali()
        elif pilih == "5":
            print("Selesai.")
            break
        else:
            print("Menu salah atau khusus admin.")


mulai()