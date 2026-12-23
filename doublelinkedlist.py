class Perkakas:
    def __init__(self, id_barang, nama, stok, kategori="-", lokasi="-", stok_min=0):
        self.id_barang = id_barang
        self.nama = nama
        self.stok = stok
        self.kategori = kategori
        self.lokasi = lokasi
        self.stok_min = stok_min
        self.prev = None
        self.next = None


class Histori:
    def __init__(self, tipe, id_barang, nama_barang, jumlah, keterangan, pelapor):
        self.tipe = tipe          # "MASUK" atau "KELUAR"
        self.id_barang = id_barang
        self.nama_barang = nama_barang
        self.jumlah = jumlah
        self.keterangan = keterangan
        self.pelapor = pelapor
        self.prev = None
        self.next = None


class DoubleLinkedListPerkakas:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def kosong(self):
        return self.head is None

    # Cari node berdasarkan ID atau Nama (case-insensitive)
    def cari_by_id_atau_nama(self, keyword):
        key = keyword.strip().lower()
        cur = self.head
        while cur:
            if cur.id_barang.lower() == key or cur.nama.lower() == key:
                return cur
            cur = cur.next
        return None

    def tambah_akhir(self, id_barang, nama, stok, kategori="-", lokasi="-", stok_min=0):
        if self.cari_by_id_atau_nama(id_barang):
            return False
        baru = Perkakas(id_barang, nama, stok, kategori, lokasi, stok_min)
        if self.kosong():
            self.head = self.tail = baru
        else:
            baru.prev = self.tail
            self.tail.next = baru
            self.tail = baru
        self.size += 1
        return True

    def hapus(self, node):
        if node.prev:
            node.prev.next = node.next
        else:
            self.head = node.next
        if node.next:
            node.next.prev = node.prev
        else:
            self.tail = node.prev
        node.prev = node.next = None
        self.size -= 1

    def tampil_semua(self):
        if self.kosong():
            print("Belum ada data perkakas.")
            return
        print("\n================ LIST PERKAKAS ================")
        print(f"{'No':<4}{'ID':<8}{'Nama':<20}{'Kategori':<14}{'Lokasi':<10}{'Stok':>5}{'Min':>5}")   # judul kolom
        print("-" * 66)                                        # garis pemisah
        cur = self.head
        no = 1
        while cur:
            print(f"{no:<4}{cur.id_barang:<8}{cur.nama:<20}{cur.kategori:<14}{cur.lokasi:<10}{cur.stok:>5}{cur.stok_min:>5}")
            cur = cur.next
            no += 1
        print("-" * 66)
        print(f"Total jenis perkakas: {self.size}")

    # Helper untuk integrasi modul Sorting/Searching milik temanmu
    def to_list(self):
        hasil = []
        cur = self.head
        while cur:
            hasil.append(cur)
            cur = cur.next
        return hasil

    def rebuild_dari_list(self, nodes):
        self.head = self.tail = None
        self.size = 0
        for n in nodes:
            n.prev = n.next = None
            if self.kosong():
                self.head = self.tail = n
            else:
                n.prev = self.tail
                self.tail.next = n
                self.tail = n
            self.size += 1


class DoubleLinkedListHistori:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def kosong(self):
        return self.head is None

    def tambah(self, tipe, id_barang, nama_barang, jumlah, keterangan, pelapor):
        baru = Histori(tipe, id_barang, nama_barang, jumlah, keterangan, pelapor)
        if self.kosong():
            self.head = self.tail = baru
        else:
            baru.prev = self.tail
            self.tail.next = baru
            self.tail = baru
        self.size += 1

    def tampil(self, filter_tipe="ALL"):
        if self.kosong():
            print("Belum ada histori perubahan data.")
            return
        cur = self.head
        no = 1
        label = {
            "ALL": "SEMUA HISTORY",
            "MASUK": "HISTORI DATA MASUK",
            "KELUAR": "HISTORI DATA KELUAR",
        }.get(filter_tipe, filter_tipe)

        print(f"\n================ {label} ================")
        while cur:
            if filter_tipe == "ALL" or cur.tipe == filter_tipe:
                print(
                    f"{no}. [{cur.tipe}] {cur.id_barang} - {cur.nama_barang} "
                    f"| {cur.jumlah} unit | Ket: {cur.keterangan} | Pelapor: {cur.pelapor}"
                )
                no += 1
            cur = cur.next
        if no == 1:
            print("Tidak ada catatan untuk kategori ini.")


def _input_int_positif(label):
    while True:
        try:
            nilai = int(input(label))
            if nilai <= 0:
                raise ValueError
            return nilai
        except ValueError:
            print("Masukkan angka bulat lebih dari 0.")


def _input_int_nol(label):
    while True:
        try:
            nilai = int(input(label))
            if nilai < 0:
                raise ValueError
            return nilai
        except ValueError:
            print("Masukkan angka bulat 0 atau lebih.")


# [Menu 2] Pelaporan Data Masuk
def lapor_data_masuk(dll_perkakas, dll_histori):
    print("\n================ PELAPORAN DATA MASUK ================")
    keyword = input("Masukkan Nama Barang : ").strip()
    jumlah = _input_int_positif("Masukkan jumlah unit masuk         : ")
    keterangan = input("Keterangan                         : ").strip()
    pelapor = input("Nama Pelapor                       : ").strip()

    target = dll_perkakas.cari_by_id_atau_nama(keyword)
    if target is None:
        print("Barang belum terdaftar. Masukkan ID baru untuk mendaftarkan perkakas.")
        id_baru = input("ID Barang Baru                     : ").strip()
        if not id_baru:
            print("ID tidak boleh kosong, gagal menambah data.")
            return
        kategori = input("Kategori Alat                      : ").strip() or "-"
        lokasi = input("Lokasi Penyimpanan                 : ").strip() or "-"
        stok_min = _input_int_nol("Stok Minimum                       : ")
        if dll_perkakas.tambah_akhir(id_baru, keyword, jumlah, kategori, lokasi, stok_min):
            dll_histori.tambah("MASUK", id_baru, keyword, jumlah, keterangan, pelapor)
            print("Perkakas baru ditambahkan & histori tercatat.")
        else:
            print("ID sudah dipakai, gagal menambah data.")
    else:
        target.stok += jumlah
        dll_histori.tambah("MASUK", target.id_barang, target.nama, jumlah, keterangan, pelapor)
        print(f"Stok {target.nama} bertambah menjadi {target.stok} unit.")


# [Menu 3] Pelaporan Data Keluar
def lapor_data_keluar(dll_perkakas, dll_histori):
    print("\n================ PELAPORAN DATA KELUAR ================")
    keyword = input("Masukkan ID barang atau Nama Barang : ").strip()
    jumlah = _input_int_positif("Masukkan jumlah unit keluar        : ")
    keterangan = input("Keterangan                         : ").strip()
    pelapor = input("Nama Pelapor                       : ").strip()

    target = dll_perkakas.cari_by_id_atau_nama(keyword)
    if target is None:
        print("Barang tidak ditemukan.")
        return
    if jumlah > target.stok:
        print(f"Stok tidak cukup. Tersedia: {target.stok} unit.")
        return

    target.stok -= jumlah
    dll_histori.tambah("KELUAR", target.id_barang, target.nama, jumlah, keterangan, pelapor)
    print(f"Pengeluaran tercatat. Sisa stok {target.nama}: {target.stok} unit.")


# [Menu 4d] Ringkasan Laporan Inventaris
def tampil_ringkasan(dll_perkakas, dll_histori):
    total_stok = 0
    cur = dll_perkakas.head
    while cur:
        total_stok += cur.stok
        cur = cur.next

    total_masuk = 0
    total_keluar = 0
    h = dll_histori.head
    while h:
        if h.tipe == "MASUK":
            total_masuk += h.jumlah
        elif h.tipe == "KELUAR":
            total_keluar += h.jumlah
        h = h.next

    print("\n================ RINGKASAN INVENTARIS ================")
    print(f"Total jenis perkakas : {dll_perkakas.size}")
    print(f"Total unit stok aktif: {total_stok}")
    print(f"Total unit masuk     : {total_masuk}")
    print(f"Total unit keluar    : {total_keluar}")

#  [Menu Hapus Data-thp1]
def hapus_data(dll_perkakas, dll_histori):
    print("\n================ HAPUS PERKAKAS ================")
    keyword = input("Masukkan ID atau Nama Barang : ").strip()
    target = dll_perkakas.cari_by_id_atau_nama(keyword)
    if target is None:
        print("Barang tidak ditemukan.")
        return
    pelapor = input("Nama Pelapor                 : ").strip()
    dll_perkakas.hapus(target)
    dll_histori.tambah("KELUAR", target.id_barang, target.nama, target.stok, "Data dihapus", pelapor)
    print(f"Data {target.nama} berhasil dihapus.")