# ====== ALGORITMA SEARCHING ======
# Memakai linear search dua arah (bidirectional) pada double linked list:

def cocok(node, mode, kata):
    if mode == "nama":
        return kata in node.nama.lower() or kata in node.id_barang.lower()
    if mode == "kategori":
        return kata in node.kategori.lower()
    if mode == "lokasi":
        return kata in node.lokasi.lower()
    return node.stok < node.stok_min


def cari_dua_arah(perkakas, mode, kata=""):
    kata = kata.strip().lower()
    depan = []
    belakang = []
    kiri = perkakas.head
    kanan = perkakas.tail

    while kiri is not None:
        if cocok(kiri, mode, kata):
            depan.append(kiri)
        if kiri is kanan:           # bertemu di satu node (jumlah data ganjil)
            break
        if cocok(kanan, mode, kata):
            belakang.append(kanan)
        if kiri.next is kanan:      # bertemu di antara dua node (jumlah data genap)
            break
        kiri = kiri.next
        kanan = kanan.prev

    belakang.reverse()              # balik supaya urutan hasil sama seperti di list
    return depan + belakang


# tampilan hasil
def tampil_hasil(hasil):
    if not hasil:
        print("Perkakas tidak ditemukan.")
        return
    print(f"\n{'No':<4}{'ID':<8}{'Nama':<20}{'Kategori':<14}{'Lokasi':<10}{'Stok':>5}{'Min':>5}  Status")
    print("-" * 75)
    no = 1
    for n in hasil:
        if n.stok < n.stok_min:
            status = "Menipis"
        else:
            status = "Aman"
        print(f"{no:<4}{n.id_barang:<8}{n.nama:<20}{n.kategori:<14}{n.lokasi:<10}"
              f"{n.stok:>5}{n.stok_min:>5}  {status}")
        no += 1
    print("-" * 75)
    print(f"Ditemukan {len(hasil)} perkakas.")


def menu_search(perkakas):
    if perkakas.kosong():
        print("Belum ada data perkakas.")
        return

    while True:
        print("\n======== MENU SEARCH PERKAKAS ========")
        print("1. Cari berdasarkan ID atau Nama")
        print("2. Cari berdasarkan Kategori")
        print("3. Cari berdasarkan Lokasi Penyimpanan")
        print("4. Tampilkan Perkakas Stok Menipis")
        print("0. Kembali ke Menu Utama")
        pilih = input("Pilih menu search: ").strip()

        if pilih == "1":
            kata = input("Masukkan ID atau nama perkakas (contoh: K001 atau obeng): ").strip()
            if kata == "":
                print("Input tidak boleh kosong.")
            else:
                tampil_hasil(cari_dua_arah(perkakas, "nama", kata))
        elif pilih == "2":
            kata = input("Masukkan kategori alat (contoh: Alat Tangan atau Alat Pukul): ").strip()
            if kata == "":
                print("Input tidak boleh kosong.")
            else:
                tampil_hasil(cari_dua_arah(perkakas, "kategori", kata))
        elif pilih == "3":
            kata = input("Masukkan lokasi penyimpanan (contoh: Rak A1 atau Rak B): ").strip()
            if kata == "":
                print("Input tidak boleh kosong.")
            else:
                tampil_hasil(cari_dua_arah(perkakas, "lokasi", kata))
        elif pilih == "4":
            print("\nPerkakas dengan stok di bawah stok minimum (perlu pengadaan ulang):")
            tampil_hasil(cari_dua_arah(perkakas, "menipis"))
        elif pilih == "0":
            break
        else:
            print("Pilihan tidak ada.")
