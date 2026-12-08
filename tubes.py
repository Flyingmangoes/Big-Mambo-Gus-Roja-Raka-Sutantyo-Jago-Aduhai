# Sistem Presensi & Database Mahasiswa Informatika 2026
# Data 2D: [NIM, Nama, Hadir, Izin, Sakit, Alpha]  (sudah terurut berdasarkan NIM)
mahasiswa = [
    [11261002, "Chelsea Neyla Rahman", 0, 0, 0, 0],
    [11261003, "Tiara Anjani", 0, 0, 0, 0],
    [11261004, "Muhammad Arfan Firdaus", 0, 0, 0, 0],
    [11261005, "Syabila Putri Zahara", 0, 0, 0, 0],
    [11261006, "Buma Ilhami", 0, 0, 0, 0],
    [11261007, "Muhammad Al Fachry Rabbani", 0, 0, 0, 0],
    [11261008, "Julio Galang Jati Prabowo", 0, 0, 0, 0],
    [11261009, "Farrel Diego Akbar", 0, 0, 0, 0],
    [11261010, "Muhammad Nazra Rayfasya", 0, 0, 0, 0],
    [11261011, "Husnul Anastasya", 0, 0, 0, 0],
    [11261012, "Aisah Safaro Mukarromah", 0, 0, 0, 0],
    [11261013, "Darren Misyantono Putra", 0, 0, 0, 0],
    [11261014, "Muhammadal Ihram", 0, 0, 0, 0],
    [11261015, "Fahreza Rizky Aditya", 0, 0, 0, 0],
    [11261016, "Hernanda M Kesek", 0, 0, 0, 0],
    [11261017, "Awang Alfha Fairuz Amien", 0, 0, 0, 0],
    [11261018, "Selpianti", 0, 0, 0, 0],
    [11261019, "Ahmad Dani", 0, 0, 0, 0],
    [11261020, "Achmad Akbar", 0, 0, 0, 0],
    [11261021, "Ramadhan Naiel", 0, 0, 0, 0],
    [11261022, "Farrel Baihaqi Al Aftah", 0, 0, 0, 0],
    [11261024, "Muhammad Affan Firdaus", 0, 0, 0, 0],
    [11261026, "Muhamad Abdul Fais", 0, 0, 0, 0],
    [11261027, "Hanifatun Nasywa", 0, 0, 0, 0],
    [11261028, "Ence Muhammad Fabian Prakasya", 0, 0, 0, 0],
    [11261031, "Fahrinisa Nur Ikhsanty", 0, 0, 0, 0],
    [11261032, "Muhammad Yasser Adlin", 0, 0, 0, 0],
    [11261033, "Muhammad Cheizrul Junizar Pratama", 0, 0, 0, 0],
    [11261034, "Ahmad Kamil", 0, 0, 0, 0],
    [11261035, "Rifqi Ahmad Lawindra", 0, 0, 0, 0],
    [11261036, "Maulana Ihsaan Sutantyo", 0, 0, 0, 0],
    [11261037, "Andhika Galih Isya Putra", 0, 0, 0, 0],
    [11261038, "Arya Janardana Mahardika", 0, 0, 0, 0],
    [11261039, "Christian Ibranata Casanova", 0, 0, 0, 0],
    [11261040, "Carisa Juliana Zahra", 0, 0, 0, 0],
    [11261041, "Yanuatius Tatra Diara", 0, 0, 0, 0],
    [11261042, "Muhammad Riyandra Alif", 0, 0, 0, 0],
    [11261043, "Marcio Heber Alexander Limbong", 0, 0, 0, 0],
    [11261044, "Muhammad Nurhadis", 0, 0, 0, 0],
    [11261045, "Muhammad Ridho Hafidzullah", 0, 0, 0, 0],
    [11261046, "Arifah Naurah", 0, 0, 0, 0],
    [11261047, "M. Rafi Wibisono", 0, 0, 0, 0],
    [11261048, "Keyvin Kharisma Nurhayat", 0, 0, 0, 0],
    [11261049, "Rizki Fadhillah", 0, 0, 0, 0],
    [11261050, "Aqiela Fadia Haya", 0, 0, 0, 0],
    [11261051, "Raka Achmad Zamani", 0, 0, 0, 0],
    [11261052, "Asyam Farel Firstio", 0, 0, 0, 0],
    [11261053, "Afifah Hamdah Syafiqah Majid", 0, 0, 0, 0],
    [11261054, "Sandrio Marito Putra", 0, 0, 0, 0],
    [11261055, "Jaisya Muhammad Arsy", 0, 0, 0, 0],
    [11261056, "Rahmat Hidayat", 0, 0, 0, 0],
    [11261057, "Rifa Nabilal Syarif", 0, 0, 0, 0],
    [11261058, "Adipati Farras Hafidz Mallu", 0, 0, 0, 0],
    [11261059, "Dea Amalia", 0, 0, 0, 0],
    [11261060, "Sezza Fitri Octavia", 0, 0, 0, 0],
    [11261061, "Naifa Najmi Nursyam", 0, 0, 0, 0],
    [11261062, "Raihana Ramadhani", 0, 0, 0, 0],
    [11261064, "Mohamad Iqbal Alfarid", 0, 0, 0, 0],
    [11261065, "Moh. Sakti Aditya", 0, 0, 0, 0],
    [11261066, "Muhammad Riffani", 0, 0, 0, 0],
    [11261067, "Muhammad Nur Hidayat", 0, 0, 0, 0],
    [11261068, "Hikmatuzyahra", 0, 0, 0, 0],
    [11261069, "Deja Astana Tawulo", 0, 0, 0, 0],
    [11261070, "Sulthan Rayhan Aryasa", 0, 0, 0, 0],
    [11261071, "Ain Jatayu", 0, 0, 0, 0],
    [11261072, "Hafizh Iftikhar Utama", 0, 0, 0, 0],
    [11261073, "Nafis Ahmad Naqila", 0, 0, 0, 0],
    [11261074, "Abelardo Tristan", 0, 0, 0, 0],
    [11261075, "Roja Fadilah", 0, 0, 0, 0],
    [11261076, "Charin Ekklesia Siahaan", 0, 0, 0, 0],
    [11261077, "Adityo Probo Prabasworo Huda", 0, 0, 0, 0],
    [11261078, "Sadil Ade Rahman", 0, 0, 0, 0],
    [11261080, "Vanthe Megan Ivana Nethania N", 0, 0, 0, 0],
    [11261081, "Muhammad Rifky Rasyifa", 0, 0, 0, 0],
    [11261082, "Faqih Ano Romadona", 0, 0, 0, 0],
    [11261083, "Muhammad Iqbal Athallah", 0, 0, 0, 0],
    [11261084, "Isaac Achmad Ibrahim", 0, 0, 0, 0],
    [11261085, "Fadhil Juan Aditama", 0, 0, 0, 0],
    [11261086, "Fadhil Ridho Nugraha", 0, 0, 0, 0],
    [11261087, "Gletzer Julio Ivanees", 0, 0, 0, 0],
    [11261088, "Evan Zuhdi Adinata", 0, 0, 0, 0],
    [11261089, "Muhammad Dafa", 0, 0, 0, 0],
    [11261090, "Neysila Marliana", 0, 0, 0, 0],
    [11261091, "Fahri Maulana Aditya", 0, 0, 0, 0],
    [11261092, "Latifah", 0, 0, 0, 0],
    [11261093, "Nizariyah Rahmadiani", 0, 0, 0, 0],
    [11261094, "Fathur Rahman", 0, 0, 0, 0],
    [11261095, "Fharel Chandra Pradita", 0, 0, 0, 0],
    [11261096, "Rinnov Zefanya Bandrang", 0, 0, 0, 0],
    [11261097, "Syahrul Ramadhan", 0, 0, 0, 0],
    [11261098, "Adidya", 0, 0, 0, 0],
    [11261099, "Ahnaf Jazilul Fawaid Hamid", 0, 0, 0, 0],
    [11261100, "Muhammad Ittaqi As-Sajjad", 0, 0, 0, 0],
    [11261101, "Muhammad Aziz Hidayatullah Putra Iswoyo", 0, 0, 0, 0],
    [11261102, "Bhakti Khoirudin Prakasa", 0, 0, 0, 0],
    [11261103, "Bintang Athar Raditya", 0, 0, 0, 0],
    [11261104, "Rizky Banyu Wardani", 0, 0, 0, 0],
    [11261105, "Muhammad Reifansyah Rozaq", 0, 0, 0, 0],
]

NAMA_STATUS = ["Hadir", "Izin", "Sakit", "Alpha"]


def kotak(teks):
    print("\n==================================")
    print(f"|{teks.center(32)}|")
    print("==================================")


def item_menu(teks):
    print(f"| {teks:<30} |")


def input_nim(pesan):
    while True:
        try:
            nim = int(input(pesan))
            if nim < 10000000 or nim > 99999999:
                print("NIM harus terdiri dari 8 digit.")
                continue
            return nim
        except ValueError:
            print("NIM harus berupa angka dan tidak boleh kosong.")


def cari_mahasiswa(data, nim):  # Linear Search
    for mhs in data:
        if mhs[0] == nim:
            return mhs
    return None


def pilih_status():
    kotak("STATUS PRESENSI")
    item_menu("1. Hadir")
    item_menu("2. Izin")
    item_menu("3. Sakit")
    item_menu("4. Alpha")
    print("==================================")

    while True:
        try:
            pilihan = int(input("Masukkan pilihan (1-4): "))
            if pilihan < 1 or pilihan > 4:
                print("Pilihan tidak valid. Silakan pilih antara 1 hingga 4.")
                continue
            return pilihan + 1  # posisi kolom di list (2=Hadir ... 5=Alpha)
        except ValueError:
            print("Pilihan harus berupa angka dan tidak boleh kosong.")


def input_jumlah(label, lama):
    while True:
        teks = input(f"Masukkan jumlah {label} baru [{lama}]: ").strip()
        if teks == "":
            return lama
        try:
            jumlah = int(teks)
            if jumlah < 0:
                print("Jumlah tidak boleh negatif.")
                continue
            return jumlah
        except ValueError:
            print("Jumlah harus berupa angka.")


def create(data):
    kotak("TAMBAH MAHASISWA")

    while True:
        nim = input_nim("Masukkan NIM (8 digit): ")
        if cari_mahasiswa(data, nim) is not None:
            print("NIM sudah terdaftar.")
            continue
        break

    while True:
        nama = input("Masukkan Nama Lengkap: ").strip()
        if nama == "":
            print("Nama tidak boleh kosong.")
            continue
        if any(huruf.isdigit() for huruf in nama):
            print("Nama tidak boleh mengandung angka.")
            continue
        break
    nama = nama.title()

    mhs_baru = [nim, nama, 0, 0, 0, 0]

    # sisipkan sesuai urutan NIM supaya data tetap terurut
    posisi = len(data)
    for i in range(len(data)):
        if data[i][0] > nim:
            posisi = i
            break
    data.insert(posisi, mhs_baru)

    kotak("Mahasiswa berhasil ditambah")


def read(data):
    if not data:
        kotak("TIDAK ADA MAHASISWA")
        return

    print("=" * 89)
    print(
        f"| {'NIM':<10} | {'Nama Lengkap':<40} | {'Hadir':<5} | {'Izin':<5} | {'Sakit':<5} | {'Alpha':<5} |")
    print("=" * 89)

    for mhs in data:
        print(
            f"| {mhs[0]:<10} | {mhs[1]:<40} | {mhs[2]:<5} | {mhs[3]:<5} | {mhs[4]:<5} | {mhs[5]:<5} |")
    print("=" * 89)
    print(f"Total: {len(data)} mahasiswa")


def update(data):
    kotak("UPDATE MAHASISWA")

    if not data:
        read(data)
        return

    nim = input_nim("Masukkan NIM yang ingin diupdate: ")
    mhs = cari_mahasiswa(data, nim)
    if mhs is None:
        print("NIM tidak ditemukan.")
        return

    print(f"\nMahasiswa: {mhs[1]}")
    print("Tekan Enter jika tidak ingin mengubah data tersebut.")

    while True:
        nama = input(f"Masukkan Nama baru [{mhs[1]}]: ").strip()
        if nama == "":
            nama = mhs[1]
            break
        if any(huruf.isdigit() for huruf in nama):
            print("Nama tidak boleh mengandung angka.")
            continue
        nama = nama.title()
        break

    hadir = input_jumlah("Hadir", mhs[2])
    izin = input_jumlah("Izin", mhs[3])
    sakit = input_jumlah("Sakit", mhs[4])
    alpha = input_jumlah("Alpha", mhs[5])

    mhs[1] = nama
    mhs[2] = hadir
    mhs[3] = izin
    mhs[4] = sakit
    mhs[5] = alpha
    kotak("Data berhasil diupdate")


def delete(data):
    kotak("HAPUS MAHASISWA")

    if not data:
        read(data)
        return

    nim = input_nim("Masukkan NIM yang ingin dihapus: ")
    mhs = cari_mahasiswa(data, nim)
    if mhs is None:
        print("NIM tidak ditemukan.")
        return

    print(f"\nApakah Anda yakin ingin menghapus {mhs[1]} (NIM {nim})?")
    while True:
        konfirmasi = input("Masukkan pilihan (y/n): ").strip().lower()
        if konfirmasi == "y":
            data.remove(mhs)
            kotak("Data berhasil dihapus")
            return
        elif konfirmasi == "n":
            kotak("Penghapusan dibatalkan")
            return
        else:
            print("Pilihan tidak valid. Silakan masukkan 'y' atau 'n'.")


def presensi_satu(data):
    nim = input_nim("Masukkan NIM mahasiswa: ")
    mhs = cari_mahasiswa(data, nim)
    if mhs is None:
        print("NIM tidak ditemukan.")
        return

    print(f"\nMahasiswa: {mhs[1]}")
    kolom = pilih_status()
    mhs[kolom] += 1
    kotak(f"Presensi {NAMA_STATUS[kolom - 2]} tercatat")


def presensi_massal(data):
    print("\nSemua mahasiswa dianggap HADIR.")
    print("Masukkan NIM yang tidak hadir. Ketik 'selesai' untuk mengakhiri.")

    tidak_hadir = []  # isi: [mahasiswa, kolom status]
    while True:
        teks = input("\nNIM tidak hadir (atau 'selesai'): ").strip().lower()
        if teks == "selesai":
            break

        try:
            nim = int(teks)
        except ValueError:
            print("NIM harus berupa angka atau ketik 'selesai'.")
            continue

        if nim < 10000000 or nim > 99999999:
            print("NIM harus terdiri dari 8 digit.")
            continue

        mhs = cari_mahasiswa(data, nim)
        if mhs is None:
            print("NIM tidak ditemukan.")
            continue

        sudah_ada = False
        for item in tidak_hadir:
            if item[0][0] == nim:
                sudah_ada = True
        if sudah_ada:
            print("NIM sudah diinput.")
            continue

        print(f"Mahasiswa: {mhs[1]}")
        kolom = pilih_status()
        tidak_hadir.append([mhs, kolom])

    for mhs in data:
        kolom = 2
        for item in tidak_hadir:
            if item[0][0] == mhs[0]:
                kolom = item[1]
        mhs[kolom] += 1

    kotak("Presensi tercatat")
    print(f"{len(data)} mahasiswa dicatat ({len(tidak_hadir)} tidak hadir).")


def presensi(data):
    kotak("CATAT PRESENSI")

    if not data:
        read(data)
        return

    item_menu("1. Per Mahasiswa")
    item_menu("2. Satu Pertemuan (Semua)")
    print("==================================")

    try:
        pilihan = int(input("Masukkan pilihan (1-2): "))
        if pilihan < 1 or pilihan > 2:
            print("Pilihan tidak valid. Silakan pilih antara 1 hingga 2.")
            return
    except ValueError:
        print("Pilihan harus berupa angka dan tidak boleh kosong.")
        return

    if pilihan == 1:
        presensi_satu(data)
    else:
        presensi_massal(data)


def rekap(data):
    kotak("REKAP PRESENSI")

    if not data:
        read(data)
        return

    print("=" * 83)
    print(
        f"| {'NIM':<10} | {'Nama Lengkap':<40} | {'Total':<5} | {'Hadir':<5} | {'%':<7} |")
    print("=" * 83)

    for mhs in data:
        total = mhs[2] + mhs[3] + mhs[4] + mhs[5]
        if total == 0:
            persen = 0.0
        else:
            persen = mhs[2] / total * 100
        persen_teks = f"{persen:.1f}%"
        print(
            f"| {mhs[0]:<10} | {mhs[1]:<40} | {total:<5} | {mhs[2]:<5} | {persen_teks:<7} |")
    print("=" * 83)


def sorting(data):  # Bubble Sort
    kotak("URUTKAN MAHASISWA")

    if not data:
        print("Data mahasiswa masih kosong.")
        return

    kotak("URUTKAN BERDASARKAN")
    item_menu("1. NIM")
    item_menu("2. Nama Lengkap")
    item_menu("3. Jumlah Hadir")
    item_menu("4. Jumlah Alpha")
    print("==================================")

    try:
        pilihan = int(input("Masukkan pilihan (1-4): "))
        if pilihan < 1 or pilihan > 4:
            print("Pilihan tidak valid. Silakan pilih antara 1 hingga 4.")
            return
    except ValueError:
        print("Pilihan harus berupa angka dan tidak boleh kosong.")
        return

    kotak("PILIH URUTAN")
    item_menu("1. Ascending")
    item_menu("2. Descending")
    print("==================================")

    try:
        urutan = int(input("Masukkan pilihan (1-2): "))
        if urutan < 1 or urutan > 2:
            print("Pilihan tidak valid. Silakan pilih antara 1 hingga 2.")
            return
    except ValueError:
        print("Pilihan harus berupa angka dan tidak boleh kosong.")
        return

    kolom_urut = [0, 1, 2, 5]  # posisi kolom: NIM, Nama, Hadir, Alpha
    kolom = kolom_urut[pilihan - 1]

    hasil = data[:]  # salinan, supaya urutan data asli tidak berubah
    n = len(hasil)

    for i in range(n - 1):
        for j in range(n - i - 1):
            kiri = hasil[j][kolom]
            kanan = hasil[j + 1][kolom]

            if kolom == 1:
                kiri = kiri.lower()
                kanan = kanan.lower()

            if urutan == 1 and kiri > kanan:
                hasil[j], hasil[j + 1] = hasil[j + 1], hasil[j]
            elif urutan == 2 and kiri < kanan:
                hasil[j], hasil[j + 1] = hasil[j + 1], hasil[j]

    if urutan == 1:
        print("\nMahasiswa berhasil diurutkan secara ascending.")
    else:
        print("\nMahasiswa berhasil diurutkan secara descending.")

    read(hasil)


def searching(data):  # Linear Search
    kotak("CARI MAHASISWA")

    if not data:
        print("Data mahasiswa masih kosong.")
        return

    item_menu("1. Cari berdasarkan NIM")
    item_menu("2. Cari berdasarkan Nama")
    print("==================================")

    try:
        pilihan = int(input("Masukkan pilihan (1-2): "))
        if pilihan < 1 or pilihan > 2:
            print("Pilihan tidak valid. Silakan pilih antara 1 hingga 2.")
            return
    except ValueError:
        print("Pilihan harus berupa angka dan tidak boleh kosong.")
        return

    hasil = []
    if pilihan == 1:
        nim = input_nim("Masukkan NIM yang ingin dicari: ")
        for mhs in data:
            if mhs[0] == nim:
                hasil.append(mhs)
                break
    else:
        kata = input("Masukkan kata kunci nama: ").strip().lower()
        if kata == "":
            print("Kata kunci tidak boleh kosong.")
            return
        for mhs in data:
            if kata in mhs[1].lower():
                hasil.append(mhs)

    if len(hasil) > 0:
        print("\nMahasiswa ditemukan:")
        read(hasil)
    else:
        print("\nMahasiswa tidak ditemukan.")


def main():
    while True:
        kotak("PRESENSI MAHASISWA")
        item_menu("1. Tambah Mahasiswa")
        item_menu("2. Lihat Daftar Mahasiswa")
        item_menu("3. Update Mahasiswa")
        item_menu("4. Hapus Mahasiswa")
        item_menu("5. Catat Presensi")
        item_menu("6. Rekap Presensi")
        item_menu("7. Urutkan Mahasiswa")
        item_menu("8. Cari Mahasiswa")
        item_menu("9. Keluar")
        print("==================================")

        try:
            pilihan = int(input("Masukkan pilihan (1-9): "))
        except (ValueError):
            print("Pilihan harus berupa angka dan tidak boleh kosong.")
            continue

        if pilihan == 1:
            create(mahasiswa)
            input("\nTekan Enter untuk kembali ke menu utama...")
        elif pilihan == 2:
            read(mahasiswa)
            input("\nTekan Enter untuk kembali ke menu utama...")
        elif pilihan == 3:
            update(mahasiswa)
            input("\nTekan Enter untuk kembali ke menu utama...")
        elif pilihan == 4:
            delete(mahasiswa)
            input("\nTekan Enter untuk kembali ke menu utama...")
        elif pilihan == 5:
            presensi(mahasiswa)
            input("\nTekan Enter untuk kembali ke menu utama...")
        elif pilihan == 6:
            rekap(mahasiswa)
            input("\nTekan Enter untuk kembali ke menu utama...")
        elif pilihan == 7:
            sorting(mahasiswa)
            input("\nTekan Enter untuk kembali ke menu utama...")
        elif pilihan == 8:
            searching(mahasiswa)
            input("\nTekan Enter untuk kembali ke menu utama...")
        elif pilihan == 9:
            print("Terima kasih telah menggunakan program ini.")
            break
        else:
            print("Pilihan tidak valid. Silakan pilih antara 1 hingga 9.")
            continue


main()
