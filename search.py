def cari_barang(perkakas, nama_barang):
    cur = perkakas.head
    kata = nama_barang.strip().lower()
    hasil = []

    while cur is not None:
        nama = (cur.nama or "").lower()
        id_barang = (cur.id_barang or "").lower()
        if kata in nama or kata in id_barang:
            hasil.append(cur)
        
        cur = cur.next
    return hasil


def menu_search(perkakas):
    while True:
        print("\n======== MENU SEARCH PERKAKAS ========")
        barang = input("Masukkan nama atau ID perkakas yang dicari: ").strip()

        if not barang:
            print("Input tidak boleh kosong.")
            continue

        hasil = cari_barang(perkakas, barang)
        if hasil:
            for item in hasil:
                print(f"Perkakas ditemukan: ID: {item.id_barang}, Nama: {item.nama}, Stok: {item.stok}")
        else:
            print("Perkakas tidak ditemukan.")

        lagi = input("Mau cari barang lain? (y/n): ").strip().lower()
        if lagi != "y":
            break