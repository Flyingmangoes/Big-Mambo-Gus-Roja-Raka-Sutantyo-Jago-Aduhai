# Data 2D
mahasiswa = [
    [11261002, "Chelsea Neyla Rahman"],
    [11261003, "Tiara Anjani"],
    [11261004, "Muhammad Arfan Firdaus"],
    [11261005, "Syabila Putri Zahara"],
    [11261006, "Buma Ilhami"],
    [11261007, "Muhammad Al Fachry Rabbani"],
    [11261008, "Julio Galang Jati Prabowo"],
    [11261009, "Farrel Diego Akbar"],
    [11261010, "Muhammad Nazra Rayfasya"],
    [11261011, "Husnul Anastasya"],
    [11261012, "Aisah Safaro Mukarromah"],
    [11261013, "Darren Misyantono Putra"],
    [11261014, "Muhammadal Ihram"],
    [11261015, "Fahreza Rizky Aditya"],
    [11261016, "Hernanda M Kesek"],
    [11261017, "Awang Alfha Fairuz Amien"],
    [11261018, "Selpianti"],
    [11261019, "Ahmad Dani"],
    [11261020, "Achmad Akbar"],
    [11261021, "Ramadhan Naiel"],
    [11261022, "Farrel Baihaqi Al Aftah"],
    [11261024, "Muhammad Affan Firdaus"],
    [11261026, "Muhamad Abdul Fais"],
    [11261027, "Hanifatun Nasywa"],
    [11261028, "Ence Muhammad Fabian Prakasya"],
    [11261031, "Fahrinisa Nur Ikhsanty"],
    [11261032, "Muhammad Yasser Adlin"],
    [11261033, "Muhammad Cheizrul Junizar Pratama"],
    [11261034, "Ahmad Kamil"],
    [11261035, "Rifqi Ahmad Lawindra"],
    [11261036, "Maulana Ihsaan Sutantyo"],
    [11261037, "Andhika Galih Isya Putra"],
    [11261038, "Arya Janardana Mahardika"],
    [11261039, "Christian Ibranata Casanova"],
    [11261040, "Carisa Juliana Zahra"],
    [11261041, "Yanuatius Tatra Diara"],
    [11261042, "Muhammad Riyandra Alif"],
    [11261043, "Marcio Heber Alexander Limbong"],
    [11261044, "Muhammad Nurhadis"],
    [11261045, "Muhammad Ridho Hafidzullah"],
    [11261046, "Arifah Naurah"],
    [11261047, "M. Rafi Wibisono"],
    [11261048, "Keyvin Kharisma Nurhayat"],
    [11261049, "Rizki Fadhillah"],
    [11261050, "Aqiela Fadia Haya"],
    [11261051, "Raka Achmad Zamani"],
    [11261052, "Asyam Farel Firstio"],
    [11261053, "Afifah Hamdah Syafiqah Majid"],
    [11261054, "Sandrio Marito Putra"],
    [11261055, "Jaisya Muhammad Arsy"],
    [11261056, "Rahmat Hidayat"],
    [11261057, "Rifa Nabilal Syarif"],
    [11261058, "Adipati Farras Hafidz Mallu"],
    [11261059, "Dea Amalia"],
    [11261060, "Sezza Fitri Octavia"],
    [11261061, "Naifa Najmi Nursyam"],
    [11261062, "Raihana Ramadhani"],
    [11261064, "Mohamad Iqbal Alfarid"],
    [11261065, "Moh. Sakti Aditya"],
    [11261066, "Muhammad Riffani"],
    [11261067, "Muhammad Nur Hidayat"],
    [11261068, "Hikmatuzyahra"],
    [11261069, "Deja Astana Tawulo"],
    [11261070, "Sulthan Rayhan Aryasa"],
    [11261071, "Ain Jatayu"],
    [11261072, "Hafizh Iftikhar Utama"],
    [11261073, "Nafis Ahmad Naqila"],
    [11261074, "Abelardo Tristan"],
    [11261075, "Roja Fadilah"],
    [11261076, "Charin Ekklesia Siahaan"],
    [11261077, "Adityo Probo Prabasworo Huda"],
    [11261078, "Sadil Ade Rahman"],
    [11261080, "Vanthe Megan Ivana Nethania N"],
    [11261081, "Muhammad Rifky Rasyifa"],
    [11261082, "Faqih Ano Romadona"],
    [11261083, "Muhammad Iqbal Athallah"],
    [11261084, "Isaac Achmad Ibrahim"],
    [11261085, "Fadhil Juan Aditama"],
    [11261086, "Fadhil Ridho Nugraha"],
    [11261087, "Gletzer Julio Ivanees"],
    [11261088, "Evan Zuhdi Adinata"],
    [11261089, "Muhammad Dafa"],
    [11261090, "Neysila Marliana"],
    [11261091, "Fahri Maulana Aditya"],
    [11261092, "Latifah"],
    [11261093, "Nizariyah Rahmadiani"],
    [11261094, "Fathur Rahman"],
    [11261095, "Fharel Chandra Pradita"],
    [11261096, "Rinnov Zefanya Bandrang"],
    [11261097, "Syahrul Ramadhan"],
    [11261098, "Adidya"],
    [11261099, "Ahnaf Jazilul Fawaid Hamid"],
    [11261100, "Muhammad Ittaqi As-Sajjad"],
    [11261101, "Muhammad Aziz Hidayatullah Putra Iswoyo"],
    [11261102, "Bhakti Khoirudin Prakasa"],
    [11261103, "Bintang Athar Raditya"],
    [11261104, "Rizky Banyu Wardani"],
    [11261105, "Muhammad Reifansyah Rozaq"]
]


def create(data):
    print("\n========================================")
    print("|           TAMBAH MAHASISWA           |")
    print("========================================")

    while True:
        try:
            nim = int(input("Masukkan NIM (8 digit): "))
            if nim < 10000000 or nim > 99999999:
                print("NIM harus terdiri dari 8 digit.")
                continue
        except ValueError:
            print("NIM harus berupa angka dan tidak boleh kosong.")
            continue

        sudah_ada = False
        for mhs in data:
            if mhs[0] == nim:
                sudah_ada = True
        if sudah_ada:
            print("NIM sudah terdaftar.")
            continue
        break

    while True:
        nama_mahasiswa = input("Masukkan Nama Lengkap: ").strip()
        if nama_mahasiswa == "":
            print("Nama tidak boleh kosong.")
            continue
        if any(huruf.isdigit() for huruf in nama_mahasiswa):
            print("Nama tidak boleh mengandung angka.")
            continue
        break
    nama_mahasiswa = nama_mahasiswa.title()

    mhs_baru = [nim, nama_mahasiswa]
    
    posisi = len(data)
    for i in range(len(data)):
        if data[i][0] > nim:
            posisi = i
            break
    data.insert(posisi, mhs_baru)

    print("\n========================================")
    print(f"| Mahasiswa ditambahkan NIM: {nim:<9} |")
    print("========================================")


def read(data):
    if not data:
        print("\n==================================")
        print("|      TIDAK ADA MAHASISWA       |")
        print("==================================")
        return

    print("=" * 57)
    print(
        f"| {'NIM':<10} | {'Nama Lengkap':<40} |")
    print("=" * 57)

    for mhs in data:
        print(
            f"| {mhs[0]:<10} | {mhs[1]:<40} |")
    print("=" * 57)
    print(f"Total: {len(data)} mahasiswa")


def update(data):
    print("\n==================================")
    print("|        UPDATE MAHASISWA        |")
    print("==================================")

    if not data:
        read(data)
        return

    print("\nDaftar Mahasiswa:")
    read(data)

    while True:
        try:
            nim = int(input("Masukkan NIM yang ingin diupdate: "))
            if nim < 10000000 or nim > 99999999:
                print("NIM harus terdiri dari 8 digit.")
                continue
        except ValueError:
            print("NIM harus berupa angka dan tidak boleh kosong.")
            continue

        for mhs in data:
            if mhs[0] == nim:
                print("\nTekan Enter jika tidak ingin mengubah data tersebut.")

                while True:
                    nama_input = input(
                        f"Masukkan Nama baru [{mhs[1]}]: ").strip()
                    if nama_input == "":
                        nama_mahasiswa = mhs[1]
                        break
                    if any(huruf.isdigit() for huruf in nama_input):
                        print("Nama tidak boleh mengandung angka.")
                        continue
                    nama_mahasiswa = nama_input.title()
                    break

                mhs[1] = nama_mahasiswa
                print("\n==================================")
                print("|  Mahasiswa berhasil diupdate   |")
                print("==================================")
                return

        print("NIM tidak ditemukan.")


def delete(data):
    print("\n==================================")
    print("|        HAPUS MAHASISWA         |")
    print("==================================")

    if not data:
        read(data)
        return

    print("\nDaftar Mahasiswa:")
    read(data)

    while True:
        try:
            nim = int(input("Masukkan NIM yang ingin dihapus: "))
            if nim < 10000000 or nim > 99999999:
                print("NIM harus terdiri dari 8 digit.")
                continue
        except ValueError:
            print("NIM harus berupa angka dan tidak boleh kosong.")
            continue

        for mhs in data:
            if mhs[0] == nim:
                print(
                    f"\nApakah Anda yakin ingin menghapus mahasiswa dengan NIM {nim}?")
                while True:
                    konfirmasi = input(
                        "Masukkan pilihan (y/n): ").strip().lower()
                    if konfirmasi == "y":
                        data.remove(mhs)
                        print("\n==================================")
                        print("|   Mahasiswa berhasil dihapus   |")
                        print("==================================")
                        return
                    elif konfirmasi == "n":
                        print("\n==================================")
                        print("|     Penghapusan dibatalkan     |")
                        print("==================================")
                        return
                    else:
                        print("Pilihan tidak valid. Silakan masukkan 'y' atau 'n'.")

        print("NIM tidak ditemukan.")


def sorting(data):  # Bubble Sort
    print("\n==================================")
    print("|       URUTKAN MAHASISWA        |")
    print("==================================")

    if not data:
        print("Data mahasiswa masih kosong.")
        return

    print("\n==================================")
    print("|      URUTKAN BERDASARKAN       |")
    print("==================================")
    print("| 1. NIM                         |")
    print("| 2. Nama Lengkap                |")
    print("==================================")

    try:
        pilihan = int(input("Masukkan pilihan (1-2): "))
        if pilihan < 1 or pilihan > 2:
            print("Pilihan tidak valid. Silakan pilih antara 1 hingga 2.")
            return
    except ValueError:
        print("Pilihan harus berupa angka dan tidak boleh kosong.")
        return

    print("\n==================================")
    print("|          PILIH URUTAN          |")
    print("==================================")
    print("| 1. Ascending                   |")
    print("| 2. Descending                  |")
    print("==================================")

    try:
        urutan = int(input("Masukkan pilihan (1-2): "))
        if urutan < 1 or urutan > 2:
            print("Pilihan tidak valid. Silakan pilih antara 1 hingga 2.")
            return
    except ValueError:
        print("Pilihan harus berupa angka dan tidak boleh kosong.")
        return

    hasil = data[:]
    n = len(hasil)

    # Ascending
    if urutan == 1:
        for i in range(n - 1):
            for j in range(n - i - 1):
                kiri = hasil[j][pilihan - 1]
                kanan = hasil[j + 1][pilihan - 1]

                if pilihan == 2:
                    kiri = kiri.lower()
                    kanan = kanan.lower()

                if kiri > kanan:
                    hasil[j], hasil[j + 1] = hasil[j + 1], hasil[j]
        print("\nMahasiswa berhasil diurutkan secara ascending.")

    # Descending
    elif urutan == 2:
        for i in range(n - 1):
            for j in range(n - i - 1):
                kiri = hasil[j][pilihan - 1]
                kanan = hasil[j + 1][pilihan - 1]

                if pilihan == 2:
                    kiri = kiri.lower()
                    kanan = kanan.lower()

                if kiri < kanan:
                    hasil[j], hasil[j + 1] = hasil[j + 1], hasil[j]
        print("\nMahasiswa berhasil diurutkan secara descending.")

    else:
        print("Pilihan tidak valid.")
        return

    read(hasil)


def searching(data):  # Linear Search
    print("\n==================================")
    print("|         CARI MAHASISWA         |")
    print("==================================")

    if not data:
        print("Data mahasiswa masih kosong.")
        return

    try:
        nim = int(input("Masukkan NIM yang ingin dicari: "))
        if nim < 10000000 or nim > 99999999:
            print("NIM harus terdiri dari 8 digit.")
            return
    except ValueError:
        print("NIM harus berupa angka dan tidak boleh kosong.")
        return

    hasil = []
    for mhs in data:
        if mhs[0] == nim:
            hasil.append(mhs)
            break

    if len(hasil) > 0:
        print("\nMahasiswa ditemukan:")
        read(hasil)
    else:
        print("\nMahasiswa dengan NIM tersebut tidak ditemukan.")


def main():
    while True:
        print("\n==================================")
        print("|       DATABASE MAHASISWA       |")
        print("==================================")
        print("| 1. Tambah Mahasiswa            |")
        print("| 2. Lihat Daftar Mahasiswa      |")
        print("| 3. Update Mahasiswa            |")
        print("| 4. Hapus Mahasiswa             |")
        print("| 5. Urutkan Mahasiswa           |")
        print("| 6. Cari Mahasiswa              |")
        print("| 7. Keluar                      |")
        print("==================================")

        try:
            pilihan = int(input("Masukkan pilihan (1-7): "))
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
            sorting(mahasiswa)
            input("\nTekan Enter untuk kembali ke menu utama...")
        elif pilihan == 6:
            searching(mahasiswa)
            input("\nTekan Enter untuk kembali ke menu utama...")
        elif pilihan == 7:
            print("Terima kasih telah menggunakan program ini.")
            break
        else:
            print("Pilihan tidak valid. Silakan pilih antara 1 hingga 7.")
            continue


main()
