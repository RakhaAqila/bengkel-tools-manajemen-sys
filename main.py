from doublelinkedlist import (                  # file linked list (nama sesuai import di sorting)
    DoubleLinkedListPerkakas, DoubleLinkedListHistori,
    lapor_data_masuk, lapor_data_keluar, tampil_ringkasan, hapus_data,
)
from search import menu_search               # file searching
from sorting import menu_sorting                # file sorting


def menu_laporan(perkakas, histori):            # submenu laporan (Menu 4)
    print("\n======== MENU LAPORAN ========")
    print("a. Semua histori\nb. Histori data masuk\nc. Histori data keluar\nd. Ringkasan inventaris")
    pilih = input("Pilih: ").strip().lower()    # lower() supaya "A" sama dengan "a"
    if pilih == "a":
        histori.tampil("ALL")
    elif pilih == "b":
        histori.tampil("MASUK")
    elif pilih == "c":
        histori.tampil("KELUAR")
    elif pilih == "d":
        tampil_ringkasan(perkakas, histori)
    else:
        print("Pilihan tidak ada.")


def main():
    perkakas = DoubleLinkedListPerkakas()       # satu list barang, dipakai bersama semua menu
    histori = DoubleLinkedListHistori()         # satu list histori

    # data awal: (ID, Nama, Stok, Kategori, Lokasi, Stok Minimum)
    data_awal = [
        ("K001", "Kunci Inggris", 3, "Alat Tangan", "Rak A1", 2),
        ("P001", "Tang", 1, "Alat Tangan", "Rak A2", 3),
        ("K002", "Kunci Pas", 5, "Alat Tangan", "Rak A1", 4),
        ("K003", "Obeng Plus", 2, "Alat Tangan", "Rak B1", 2),
        ("B001", "Palu", 6, "Alat Pukul", "Rak C1", 2),
    ]
    for id_barang, nama, stok, kategori, lokasi, stok_min in data_awal:     # ulangi untuk tiap data
        perkakas.tambah_akhir(id_barang, nama, stok, kategori, lokasi, stok_min)
        histori.tambah("MASUK", id_barang, nama, stok, "Stok awal", "Sistem")  # catat di histori

    while True:
        print("\n======== SISTEM INVENTARIS PERKAKAS BENGKEL ========")
        print("1. Tampil Semua Perkakas")
        print("2. Pelaporan Data Masuk")
        print("3. Pelaporan Data Keluar")
        print("4. Laporan Inventaris")
        print("5. Cari Perkakas   (Searching)")
        print("6. Urutkan Perkakas (Sorting)")
        print("7. Hapus Perkakas")          # di bawah print menu 6
        print("0. Keluar")
        pilih = input("Pilih menu: ").strip()

        if pilih == "1":
            perkakas.tampil_semua()
        elif pilih == "2":
            lapor_data_masuk(perkakas, histori)
        elif pilih == "3":
            lapor_data_keluar(perkakas, histori)
        elif pilih == "4":
            menu_laporan(perkakas, histori)
        elif pilih == "5":
            menu_search(perkakas)               # kirim list barang ke fungsi searching
        elif pilih == "6":
            menu_sorting(perkakas)              # kirim list barang ke fungsi sorting
        elif pilih == "7":                  # di atas pilih == "0"
            hapus_data(perkakas, histori)
        elif pilih == "0":
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak ada.")


if __name__ == "__main__":
    main()