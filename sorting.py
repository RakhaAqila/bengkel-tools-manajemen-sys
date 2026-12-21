from doublelinkedlist import DoubleLinkedListPerkakas


# nilai yang dibandingkan sesuai pilihan
def ambil_kunci(node, pilihan):
    if pilihan == "1":
        return node.id_barang.lower()
    if pilihan == "2":
        return node.nama.lower()
    return node.stok


# salin list supaya data asli tidak berubah
def salin_list(perkakas):
    salinan = DoubleLinkedListPerkakas()
    cur = perkakas.head
    while cur is not None:
        salinan.tambah_akhir(cur.id_barang, cur.nama, cur.stok)
        cur = cur.next
    return salinan


# bagi list menjadi dua di bagian tengah
def bagi_dua(head):
    lambat = head
    cepat = head.next
    while cepat is not None and cepat.next is not None:
        lambat = lambat.next
        cepat = cepat.next.next
    kanan = lambat.next
    lambat.next = None
    kanan.prev = None
    return head, kanan


# gabungkan dua list yang sudah urut
def gabung(kiri, kanan, pilihan):
    head = None
    tail = None
    while kiri is not None or kanan is not None:
        if kanan is None or (kiri is not None and ambil_kunci(kiri, pilihan) <= ambil_kunci(kanan, pilihan)):
            node = kiri
            kiri = kiri.next
        else:
            node = kanan
            kanan = kanan.next

        # sambungkan node ke ujung hasil
        node.prev = tail
        node.next = None
        if head is None:
            head = node
        else:
            tail.next = node
        tail = node
    return head


def merge_sort(head, pilihan):
    if head is None or head.next is None:   # kosong atau tinggal 1 data
        return head
    kiri, kanan = bagi_dua(head)
    kiri = merge_sort(kiri, pilihan)
    kanan = merge_sort(kanan, pilihan)
    return gabung(kiri, kanan, pilihan)


def menu_sorting(perkakas):
    if perkakas.kosong():
        print("Belum ada data perkakas.")
        return

    print("\n======== MENU SORTING PERKAKAS ========")
    print("1. ID\n2. Nama\n3. Jumlah Stok")
    pilihan = input("Urutkan berdasarkan: ").strip()
    if pilihan not in ("1", "2", "3"):
        print("Pilihan tidak ada.")
        return

    arah = input("1. Menaik  2. Menurun : ").strip()
    if arah not in ("1", "2"):
        print("Pilihan tidak ada.")
        return

    hasil = salin_list(perkakas)
    hasil.head = merge_sort(hasil.head, pilihan)

    # cari ujung belakang hasil urut
    hasil.tail = hasil.head
    while hasil.tail.next is not None:
        hasil.tail = hasil.tail.next

    # menaik dibaca dari head, menurun dibaca dari tail
    cur = hasil.head if arah == "1" else hasil.tail
    while cur is not None:
        print(f"ID: {cur.id_barang}, Nama: {cur.nama}, Stok: {cur.stok}")
        cur = cur.next if arah == "1" else cur.prev