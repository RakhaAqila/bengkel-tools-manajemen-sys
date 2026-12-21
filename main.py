from doublelinkedlist import (                       # ambil isi dari file linked_list.py
    DoubleLinkedListPerkakas, DoubleLinkedListHistori,
    lapor_data_masuk, lapor_data_keluar, tampil_ringkasan,
)


def menu_laporan(perkakas, histori):            # submenu laporan
    print("\na. Semua histori\nb. Data masuk\nc. Data keluar\nd. Ringkasan")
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
    perkakas = DoubleLinkedListPerkakas()       # list barang (dibuat sekali saja)
    histori = DoubleLinkedListHistori()         # list catatan
    while True:                                 # menu terus berulang
        print("\n======== INVENTARIS BENGKEL ========")
        print("1. Tampil Perkakas\n2. Data Masuk\n3. Data Keluar\n4. Laporan\n0. Keluar")
        pilih = input("Pilih menu: ").strip()
        if pilih == "1":
            perkakas.tampil_semua()
        elif pilih == "2":
            lapor_data_masuk(perkakas, histori)
        elif pilih == "3":
            lapor_data_keluar(perkakas, histori)
        elif pilih == "4":
            menu_laporan(perkakas, histori)
        # menu sorting & searching dari temanmu ditambahkan di sini
        elif pilih == "0":
            print("Program selesai.")
            break                               # hentikan perulangan
        else:
            print("Pilihan tidak ada.")


if __name__ == "__main__":                      # jalan hanya jika file ini dijalankan langsung
    main()
