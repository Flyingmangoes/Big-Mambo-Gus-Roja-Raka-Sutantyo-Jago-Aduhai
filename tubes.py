"""
Sistem Presensi & Database Mahasiswa Informatika 2026
Tugas Besar - CLI Python

Struktur data (list 2D):
    data = [nim, nama, hadir, izin, sakit, alpha]
"""

# ============================================================
# DATA AWAL (sudah terurut berdasarkan NIM)
# ============================================================
data = [
    ["11261002", "Chelsea Neyla Rahman", 0, 0, 0, 0],
    ["11261003", "Tiara Anjani", 0, 0, 0, 0],
    ["11261004", "Muhammad Arfan Firdaus", 0, 0, 0, 0],
    ["11261005", "Syabila Putri Zahara", 0, 0, 0, 0],
    ["11261006", "Buma Ilhami", 0, 0, 0, 0],
    ["11261007", "Muhammad Al Fachry Rabbani", 0, 0, 0, 0],
    ["11261008", "Julio Galang Jati Prabowo", 0, 0, 0, 0],
    ["11261009", "Farrel Diego Akbar", 0, 0, 0, 0],
    ["11261010", "Muhammad Nazra Rayfasya", 0, 0, 0, 0],
    ["11261011", "Husnul Anastasya", 0, 0, 0, 0],
    ["11261012", "Aisah Safaro Mukarromah", 0, 0, 0, 0],
    ["11261013", "Darren Misyantono Putra", 0, 0, 0, 0],
    ["11261014", "Muhammadal Ihram", 0, 0, 0, 0],
    ["11261015", "Fahreza Rizky Aditya", 0, 0, 0, 0],
    ["11261016", "Hernanda M Kesek", 0, 0, 0, 0],
    ["11261017", "Awang Alfha Fairuz Amien", 0, 0, 0, 0],
    ["11261018", "Selpianti", 0, 0, 0, 0],
    ["11261019", "Ahmad Dani", 0, 0, 0, 0],
    ["11261020", "Achmad Akbar", 0, 0, 0, 0],
    ["11261021", "Ramadhan Naiel", 0, 0, 0, 0],
    ["11261022", "Farrel Baihaqi Al Aftah", 0, 0, 0, 0],
    ["11261024", "Muhammad Affan Firdaus", 0, 0, 0, 0],
    ["11261026", "Muhamad Abdul Fais", 0, 0, 0, 0],
    ["11261027", "Hanifatun Nasywa", 0, 0, 0, 0],
    ["11261028", "Ence Muhammad Fabian Prakasya", 0, 0, 0, 0],
    ["11261031", "Fahrinisa Nur Ikhsanty", 0, 0, 0, 0],
    ["11261032", "Muhammad Yasser Adlin", 0, 0, 0, 0],
    ["11261033", "Muhammad Cheizrul Junizar Pratama", 0, 0, 0, 0],
    ["11261034", "Ahmad Kamil", 0, 0, 0, 0],
    ["11261035", "Rifqi Ahmad Lawindra", 0, 0, 0, 0],
    ["11261036", "Maulana Ihsaan Sutantyo", 0, 0, 0, 0],
    ["11261037", "Andhika Galih Isya Putra", 0, 0, 0, 0],
    ["11261038", "Arya Janardana Mahardika", 0, 0, 0, 0],
    ["11261039", "Christian Ibranata Casanova", 0, 0, 0, 0],
    ["11261040", "Carisa Juliana Zahra", 0, 0, 0, 0],
    ["11261041", "Yanuatius Tatra Diara", 0, 0, 0, 0],
    ["11261042", "Muhammad Riyandra Alif", 0, 0, 0, 0],
    ["11261043", "Marcio Heber Alexander Limbong", 0, 0, 0, 0],
    ["11261044", "Muhammad Nurhadis", 0, 0, 0, 0],
    ["11261045", "Muhammad Ridho Hafidzullah", 0, 0, 0, 0],
    ["11261046", "Arifah Naurah", 0, 0, 0, 0],
    ["11261047", "M. Rafi Wibisono", 0, 0, 0, 0],
    ["11261048", "Keyvin Kharisma Nurhayat", 0, 0, 0, 0],
    ["11261049", "Rizki Fadhillah", 0, 0, 0, 0],
    ["11261050", "Aqiela Fadia Haya", 0, 0, 0, 0],
    ["11261051", "Raka Achmad Zamani", 0, 0, 0, 0],
    ["11261052", "Asyam Farel Firstio", 0, 0, 0, 0],
    ["11261053", "Afifah Hamdah Syafiqah Majid", 0, 0, 0, 0],
    ["11261054", "Sandrio Marito Putra", 0, 0, 0, 0],
    ["11261055", "Jaisya Muhammad Arsy", 0, 0, 0, 0],
    ["11261056", "Rahmat Hidayat", 0, 0, 0, 0],
    ["11261057", "Rifa Nabilal Syarif", 0, 0, 0, 0],
    ["11261058", "Adipati Farras Hafidz Mallu", 0, 0, 0, 0],
    ["11261059", "Dea Amalia", 0, 0, 0, 0],
    ["11261060", "Sezza Fitri Octavia", 0, 0, 0, 0],
    ["11261061", "Naifa Najmi Nursyam", 0, 0, 0, 0],
    ["11261062", "Raihana Ramadhani", 0, 0, 0, 0],
    ["11261064", "Mohamad Iqbal Alfarid", 0, 0, 0, 0],
    ["11261065", "Moh. Sakti Aditya", 0, 0, 0, 0],
    ["11261066", "Muhammad Riffani", 0, 0, 0, 0],
    ["11261067", "Muhammad Nur Hidayat", 0, 0, 0, 0],
    ["11261068", "Hikmatuzyahra", 0, 0, 0, 0],
    ["11261069", "Deja Astana Tawulo", 0, 0, 0, 0],
    ["11261070", "Sulthan Rayhan Aryasa", 0, 0, 0, 0],
    ["11261071", "Ain Jatayu", 0, 0, 0, 0],
    ["11261072", "Hafizh Iftikhar Utama", 0, 0, 0, 0],
    ["11261073", "Nafis Ahmad Naqila", 0, 0, 0, 0],
    ["11261074", "Abelardo Tristan", 0, 0, 0, 0],
    ["11261075", "Roja Fadilah", 0, 0, 0, 0],
    ["11261076", "Charin Ekklesia Siahaan", 0, 0, 0, 0],
    ["11261077", "Adityo Probo Prabasworo Huda", 0, 0, 0, 0],
    ["11261078", "Sadil Ade Rahman", 0, 0, 0, 0],
    ["11261080", "Vanthe Megan Ivana Nethania N", 0, 0, 0, 0],
    ["11261081", "Muhammad Rifky Rasyifa", 0, 0, 0, 0],
    ["11261082", "Faqih Ano Romadona", 0, 0, 0, 0],
    ["11261083", "Muhammad Iqbal Athallah", 0, 0, 0, 0],
    ["11261084", "Isaac Achmad Ibrahim", 0, 0, 0, 0],
    ["11261085", "Fadhil Juan Aditama", 0, 0, 0, 0],
    ["11261086", "Fadhil Ridho Nugraha", 0, 0, 0, 0],
    ["11261087", "Gletzer Julio Ivanees", 0, 0, 0, 0],
    ["11261088", "Evan Zuhdi Adinata", 0, 0, 0, 0],
    ["11261089", "Muhammad Dafa", 0, 0, 0, 0],
    ["11261090", "Neysila Marliana", 0, 0, 0, 0],
    ["11261091", "Fahri Maulana Aditya", 0, 0, 0, 0],
    ["11261092", "Latifah", 0, 0, 0, 0],
    ["11261093", "Nizariyah Rahmadiani", 0, 0, 0, 0],
    ["11261094", "Fathur Rahman", 0, 0, 0, 0],
    ["11261095", "Fharel Chandra Pradita", 0, 0, 0, 0],
    ["11261096", "Rinnov Zefanya Bandrang", 0, 0, 0, 0],
    ["11261097", "Syahrul Ramadhan", 0, 0, 0, 0],
    ["11261098", "Adidya", 0, 0, 0, 0],
    ["11261099", "Ahnaf Jazilul Fawaid Hamid", 0, 0, 0, 0],
    ["11261100", "Muhammad Ittaqi As-Sajjad", 0, 0, 0, 0],
    ["11261101", "Muhammad Aziz Hidayatullah Putra Iswoyo", 0, 0, 0, 0],
    ["11261102", "Bhakti Khoirudin Prakasa", 0, 0, 0, 0],
    ["11261103", "Bintang Athar Raditya", 0, 0, 0, 0],
    ["11261104", "Rizky Banyu Wardani", 0, 0, 0, 0],
    ["11261105", "Muhammad Reifansyah Rozaq", 0, 0, 0, 0],
]

# Urutan kolom status presensi: index kolom di dalam list
STATUS = {"H": 2, "I": 3, "S": 4, "A": 5}
NAMA_STATUS = {"H": "Hadir", "I": "Izin", "S": "Sakit", "A": "Alpha"}


# ============================================================
# VALIDASI INPUT (try & except)
# ============================================================
def input_nim(pesan="Masukkan NIM (8 digit): "):
    """Meminta NIM sampai valid (8 digit angka)."""
    while True:
        try:
            nim = input(pesan).strip()
            if not nim.isdigit():
                raise ValueError("NIM hanya boleh berisi angka.")
            if len(nim) != 8:
                raise ValueError("NIM harus terdiri dari 8 digit.")
            return nim
        except ValueError as e:
            print(f"[!] Input tidak valid: {e}")


def input_nama(pesan="Masukkan nama lengkap: "):
    """Meminta nama sampai valid (tidak kosong, tidak berisi angka)."""
    while True:
        try:
            nama = input(pesan).strip()
            if nama == "":
                raise ValueError("Nama tidak boleh kosong.")
            if any(huruf.isdigit() for huruf in nama):
                raise ValueError("Nama tidak boleh mengandung angka.")
            return nama.title()
        except ValueError as e:
            print(f"[!] Input tidak valid: {e}")


def input_pilihan(pesan, batas_bawah, batas_atas):
    """Meminta angka dalam rentang tertentu."""
    while True:
        try:
            angka = int(input(pesan))
            if angka < batas_bawah or angka > batas_atas:
                raise ValueError(f"Pilih angka {batas_bawah}-{batas_atas}.")
            return angka
        except ValueError as e:
            print(f"[!] Input tidak valid: {e}")


def input_status():
    """Meminta status presensi H/I/S/A."""
    while True:
        try:
            status = input("Status (H=Hadir, I=Izin, S=Sakit, A=Alpha): ").strip().upper()
            if status not in STATUS:
                raise ValueError("Status harus H, I, S, atau A.")
            return status
        except ValueError as e:
            print(f"[!] Input tidak valid: {e}")


# ============================================================
# FUNGSI BANTU
# ============================================================
def cari_index_nim(nim):
    """Searching: sequential search berdasarkan NIM. Return index atau -1."""
    for i in range(len(data)):
        if data[i][0] == nim:
            return i
    return -1


def garis(panjang=88):
    print("=" * panjang)


def tampilkan_tabel(daftar):
    """Menampilkan list 2D dalam bentuk tabel."""
    garis()
    print(f"{'No':<4}{'NIM':<11}{'Nama Lengkap':<42}{'H':>4}{'I':>4}{'S':>4}{'A':>4}")
    garis()
    if len(daftar) == 0:
        print("(data kosong)")
    for nomor, mhs in enumerate(daftar, start=1):
        print(f"{nomor:<4}{mhs[0]:<11}{mhs[1]:<42}{mhs[2]:>4}{mhs[3]:>4}{mhs[4]:>4}{mhs[5]:>4}")
    garis()
    print(f"Total: {len(daftar)} mahasiswa")


# ============================================================
# CRUD
# ============================================================
def create():
    """CREATE: menambahkan data mahasiswa baru."""
    print("\n--- TAMBAH MAHASISWA ---")
    nim = input_nim()
    if cari_index_nim(nim) != -1:
        print("[!] NIM sudah terdaftar.")
        return
    nama = input_nama()
    data.append([nim, nama, 0, 0, 0, 0])
    print(f"[+] {nama} berhasil ditambahkan.")


def read():
    """READ: menampilkan seluruh data mahasiswa."""
    print("\n--- DATA MAHASISWA ---")
    tampilkan_tabel(data)


def update():
    """UPDATE: mengubah nama / NIM mahasiswa."""
    print("\n--- UBAH DATA MAHASISWA ---")
    nim = input_nim("NIM mahasiswa yang diubah: ")
    idx = cari_index_nim(nim)
    if idx == -1:
        print("[!] NIM tidak ditemukan.")
        return

    print(f"Data saat ini: {data[idx][0]} - {data[idx][1]}")
    print("1. Ubah nama")
    print("2. Ubah NIM")
    pilihan = input_pilihan("Pilih (1-2): ", 1, 2)

    if pilihan == 1:
        data[idx][1] = input_nama("Nama baru: ")
        print("[~] Nama berhasil diubah.")
    else:
        nim_baru = input_nim("NIM baru: ")
        if cari_index_nim(nim_baru) != -1:
            print("[!] NIM baru sudah dipakai mahasiswa lain.")
        else:
            data[idx][0] = nim_baru
            print("[~] NIM berhasil diubah.")


def delete():
    """DELETE: menghapus data mahasiswa."""
    print("\n--- HAPUS MAHASISWA ---")
    nim = input_nim("NIM mahasiswa yang dihapus: ")
    idx = cari_index_nim(nim)
    if idx == -1:
        print("[!] NIM tidak ditemukan.")
        return

    konfirmasi = input(f"Yakin hapus {data[idx][1]}? (y/n): ").strip().lower()
    if konfirmasi == "y":
        data.pop(idx)
        print("[-] Data berhasil dihapus.")
    else:
        print("Penghapusan dibatalkan.")


# ============================================================
# PRESENSI
# ============================================================
def catat_presensi():
    """Mencatat presensi satu mahasiswa."""
    print("\n--- CATAT PRESENSI ---")
    nim = input_nim()
    idx = cari_index_nim(nim)
    if idx == -1:
        print("[!] NIM tidak ditemukan.")
        return
    print(f"Mahasiswa: {data[idx][1]}")
    status = input_status()
    data[idx][STATUS[status]] += 1
    print(f"[+] Presensi {NAMA_STATUS[status]} tercatat.")


def presensi_massal():
    """Mencatat presensi satu pertemuan untuk semua mahasiswa (default Hadir)."""
    print("\n--- PRESENSI SATU PERTEMUAN ---")
    print("Semua mahasiswa dianggap HADIR. Masukkan NIM yang tidak hadir.")
    print("Ketik 'selesai' untuk mengakhiri.\n")

    tidak_hadir = []  # list [index, status]
    while True:
        teks = input("NIM tidak hadir (atau 'selesai'): ").strip().lower()
        if teks == "selesai":
            break
        try:
            if not teks.isdigit() or len(teks) != 8:
                raise ValueError("NIM harus 8 digit angka.")
            idx = cari_index_nim(teks)
            if idx == -1:
                raise ValueError("NIM tidak ditemukan.")
            if any(item[0] == idx for item in tidak_hadir):
                raise ValueError("NIM sudah diinput.")
        except ValueError as e:
            print(f"[!] {e}")
            continue
        print(f"   {data[idx][1]}")
        status = input_status()
        tidak_hadir.append([idx, status])

    for i in range(len(data)):
        status = "H"
        for item in tidak_hadir:
            if item[0] == i:
                status = item[1]
        data[i][STATUS[status]] += 1
    print(f"[+] Presensi {len(data)} mahasiswa tercatat ({len(tidak_hadir)} tidak hadir).")


def rekap_presensi():
    """Menampilkan persentase kehadiran tiap mahasiswa."""
    print("\n--- REKAP PRESENSI ---")
    garis()
    print(f"{'NIM':<11}{'Nama Lengkap':<42}{'Total':>6}{'Hadir':>7}{'%':>8}")
    garis()
    for mhs in data:
        total = mhs[2] + mhs[3] + mhs[4] + mhs[5]
        if total == 0:
            persen = 0.0
        else:
            persen = mhs[2] / total * 100
        print(f"{mhs[0]:<11}{mhs[1]:<42}{total:>6}{mhs[2]:>7}{persen:>7.1f}%")
    garis()


# ============================================================
# SORTING & SEARCHING
# ============================================================
def urutkan_data():
    """Sorting: selection sort (ascending / descending)."""
    print("\n--- URUTKAN DATA ---")
    print("1. Berdasarkan NIM")
    print("2. Berdasarkan Nama")
    print("3. Berdasarkan Jumlah Hadir")
    kolom_pilihan = input_pilihan("Pilih (1-3): ", 1, 3)
    print("1. Naik (A-Z / kecil-besar)")
    print("2. Turun (Z-A / besar-kecil)")
    arah = input_pilihan("Pilih (1-2): ", 1, 2)

    kolom = {1: 0, 2: 1, 3: 2}[kolom_pilihan]
    n = len(data)

    for i in range(n - 1):
        terpilih = i
        for j in range(i + 1, n):
            a = data[j][kolom]
            b = data[terpilih][kolom]
            if kolom == 1:  # nama dibandingkan tanpa peduli huruf besar/kecil
                a = a.lower()
                b = b.lower()
            if arah == 1:
                if a < b:
                    terpilih = j
            else:
                if a > b:
                    terpilih = j
        if terpilih != i:
            data[i], data[terpilih] = data[terpilih], data[i]

    print("[~] Data berhasil diurutkan.")
    tampilkan_tabel(data)


def cari_data():
    """Searching: sequential search berdasarkan NIM atau nama."""
    print("\n--- CARI MAHASISWA ---")
    print("1. Cari berdasarkan NIM")
    print("2. Cari berdasarkan Nama")
    pilihan = input_pilihan("Pilih (1-2): ", 1, 2)

    hasil = []
    if pilihan == 1:
        nim = input_nim()
        idx = cari_index_nim(nim)
        if idx != -1:
            hasil.append(data[idx])
    else:
        kata = input("Kata kunci nama: ").strip().lower()
        for mhs in data:
            if kata in mhs[1].lower():
                hasil.append(mhs)

    if len(hasil) == 0:
        print("[!] Data tidak ditemukan.")
    else:
        tampilkan_tabel(hasil)


# ============================================================
# MENU
# ============================================================
def tampilkan_menu():
    print("\n" + "=" * 46)
    print("   SISTEM PRESENSI & DATABASE MAHASISWA")
    print("          INFORMATIKA 2026")
    print("=" * 46)
    print(" 1. Tampilkan Data Mahasiswa")
    print(" 2. Tambah Mahasiswa")
    print(" 3. Ubah Data Mahasiswa")
    print(" 4. Hapus Mahasiswa")
    print(" 5. Catat Presensi (per mahasiswa)")
    print(" 6. Presensi Satu Pertemuan (semua)")
    print(" 7. Rekap Presensi")
    print(" 8. Urutkan Data")
    print(" 9. Cari Mahasiswa")
    print(" 0. Keluar")
    print("=" * 46)


def main():
    while True:
        tampilkan_menu()
        pilihan = input_pilihan("Pilih menu (0-9): ", 0, 9)

        if pilihan == 1:
            read()
        elif pilihan == 2:
            create()
        elif pilihan == 3:
            update()
        elif pilihan == 4:
            delete()
        elif pilihan == 5:
            catat_presensi()
        elif pilihan == 6:
            presensi_massal()
        elif pilihan == 7:
            rekap_presensi()
        elif pilihan == 8:
            urutkan_data()
        elif pilihan == 9:
            cari_data()
        else:
            print("Terima kasih. Program selesai.")
            break


if __name__ == "__main__":
    main()