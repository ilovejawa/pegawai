# KELAS INDUK
class Pegawai:
    def __init__(self, nama, id_pegawai, gaji_pokok):
        self.nama = nama
        self.id_pegawai = id_pegawai
        self.gaji_pokok = gaji_pokok

    def tampilkan_info(self):
        print(f"Nama: {self.nama}")
        print(f"ID: {self.id_pegawai}")
        print(f"Gaji Pokok: {self.gaji_pokok}")


# KELAS TURUNAN
class PegawaiTetap(Pegawai):
    def __init__(self, nama, id_pegawai, gaji_pokok, tunjangan):
        super().__init__(nama, id_pegawai, gaji_pokok)
        self.tunjangan = tunjangan

    def tampilkan_semua(self):
        self.tampilkan_info()  # pakai method parent (tidak override)
        print(f"Tunjangan: {self.tunjangan}")
        print(f"Total Gaji: {self.gaji_pokok + self.tunjangan}")


class PegawaiKontrak(Pegawai):
    def __init__(self, nama, id_pegawai, gaji_pokok, lama_kontrak):
        super().__init__(nama, id_pegawai, gaji_pokok)
        self.lama_kontrak = lama_kontrak

    def tampilkan_semua(self):
        self.tampilkan_info()
        print(f"Lama Kontrak: {self.lama_kontrak} bulan")


class Manager(Pegawai):
    def __init__(self, nama, id_pegawai, gaji_pokok, jumlah_tim):
        super().__init__(nama, id_pegawai, gaji_pokok)
        self.jumlah_tim = jumlah_tim

    def tampilkan_semua(self):
        self.tampilkan_info()
        print(f"Jumlah Tim: {self.jumlah_tim}")


# FUNGSI VALIDASI
def input_angka(pesan):
    while True:
        try:
            nilai = int(input(pesan))
            return nilai
        except:
            print("Input harus angka!")


def input_tidak_kosong(pesan):
    while True:
        nilai = input(pesan)
        if nilai.strip() == "":
            print("Input tidak boleh kosong!")
        else:
            return nilai


# PROGRAM UTAMA
data_pegawai = []

while True:
    print("\n=== MENU UTAMA ===")
    print("1. Tambah Pegawai Tetap")
    print("2. Tambah Pegawai Kontrak")
    print("3. Tambah Manager")
    print("4. Tampilkan Semua Data")
    print("5. Cari Pegawai (ID)")
    print("6. Hapus Pegawai (ID)")
    print("7. Jumlah Pegawai per Jenis")
    print("8. Keluar")

    pilihan = input("Pilih menu: ")

    # TAMBAH PEGAWAI TETAP
    if pilihan == "1":
        nama = input_tidak_kosong("Nama: ")
        id_pegawai = input_tidak_kosong("ID: ")
        gaji = input_angka("Gaji Pokok: ")
        tunjangan = input_angka("Tunjangan: ")

        pegawai = PegawaiTetap(nama, id_pegawai, gaji, tunjangan)
        data_pegawai.append(pegawai)
        print("Data Pegawai Tetap berhasil ditambahkan!")

    # PEGAWAI KONTRAK
    elif pilihan == "2":
        nama = input_tidak_kosong("Nama: ")
        id_pegawai = input_tidak_kosong("ID: ")
        gaji = input_angka("Gaji Pokok: ")
        lama = input_angka("Lama Kontrak (bulan): ")

        pegawai = PegawaiKontrak(nama, id_pegawai, gaji, lama)
        data_pegawai.append(pegawai)
        print("Data Pegawai Kontrak berhasil ditambahkan!")

    # MANAGER
    elif pilihan == "3":
        nama = input_tidak_kosong("Nama: ")
        id_pegawai = input_tidak_kosong("ID: ")
        gaji = input_angka("Gaji Pokok: ")
        tim = input_angka("Jumlah Tim: ")

        pegawai = Manager(nama, id_pegawai, gaji, tim)
        data_pegawai.append(pegawai)
        print("Data Manager berhasil ditambahkan!")

    # TAMPILKAN DATA
    elif pilihan == "4":
        if not data_pegawai:
            print("Belum ada data!")
        else:
            print("\n=== DATA PEGAWAI ===")
            for i, p in enumerate(data_pegawai, start=1):
                print(f"\nData ke-{i}")
                p.tampilkan_semua()
                print("------------------")

    # CARI DATA
    elif pilihan == "5":
        cari_id = input("Masukkan ID: ")
        ditemukan = False

        for p in data_pegawai:
            if p.id_pegawai == cari_id:
                print("\nData ditemukan:")
                p.tampilkan_semua()
                ditemukan = True
                break

        if not ditemukan:
            print("Data tidak ditemukan!")

    # HAPUS DATA
    elif pilihan == "6":
        hapus_id = input("Masukkan ID yang akan dihapus: ")
        for p in data_pegawai:
            if p.id_pegawai == hapus_id:
                data_pegawai.remove(p)
                print("Data berhasil dihapus!")
                break
        else:
            print("Data tidak ditemukan!")

    # JUMLAH PER JENIS
    elif pilihan == "7":
        tetap = sum(isinstance(p, PegawaiTetap) for p in data_pegawai)
        kontrak = sum(isinstance(p, PegawaiKontrak) for p in data_pegawai)
        manager = sum(isinstance(p, Manager) for p in data_pegawai)

        print("\nJumlah Pegawai:")
        print(f"Pegawai Tetap: {tetap}")
        print(f"Pegawai Kontrak: {kontrak}")
        print(f"Manager: {manager}")

    # KELUAR
    elif pilihan == "8":
        print("Terima kasih!")
        break

    else:
        print("Pilihan tidak valid!")