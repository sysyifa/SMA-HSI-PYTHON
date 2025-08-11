#(tugas pekan 2)

                 #(kasir cerdas)

def tampilkan_header():
    print("=" * 44)
    print("         SELAMAT DATANG DI TOKO SERBAGUNA  ")
    print("=" * 44)
    print("\n---Masukan Detail Barang---")
    print("(ketik'selesai' di nama barang untuk selesai)\n")

def hitung_subtotal (daftar_harga,daftar_jumlah):
    subtotal = 0
    for i in range(len(daftar_harga)):
        subtotal +=daftar_harga [i] * daftar_jumlah[i]
    return subtotal

def hitung_diskon (subtotal):
    if subtotal > 1000000:
        diskon = subtotal *0.10
        persen_diskon = 10
    elif subtotal > 5000000:
        diskon = subtotal * 0.05
        persen = diskon = 5
    else:
        diskon = 0
        persen_diskon = 0
    return diskon, persen_diskon 

def tampilkan_struk(semua_nama,semua_harga,semua_jumlah,subtotal,total_diskon,persen_diskon):
    print("\n"+"=" * 44)
    print("        STRUK PEMBELIAN ANDA  ")
    print("=" * 44)
    print("Detail Belanja:")
    for i in range (len(semua_nama)):
        print(f"{i + 1}.{semua_nama[i]} ({semua_jumlah[i]} x Rp {semua_jumlah[i]:.2f}) = Rp {semua_harga[i]* semua_jumlah[i]: .2f}") 
    print("-"* 44)
    print(f"subtotal : Rp {subtotal : .2f}")
    print(f"Diskon ({persen_diskon}%) : - Rp {total_diskon:.2f}")
    print("-"*44)
    total_akhir = subtotal - total_diskon
    print(f"Total Yang harus di bayar: Rp {total_akhir:.2f}")
    print("=" *44)
    print("        TERIMAKASIH SUDAH BERBELANJA!")
    print("="* 44)

#alur program utama
daftar_nama_barang = []
daftar_harga_barang = []
daftar_jumlah_barang = []

tampilkan_header()

while True:
    nama_barang = input("Nama barang:")
    if nama_barang.lower() == 'selesai':
        break
    try:
        nama_barang = float(input("Harga Satuan: Rp"))
        jummlah_barang = float(input("jumlah:"))
        daftar_nama_barang.append(nama_barang)
        daftar_harga_barang.append(nama_barang)
        daftar_jumlah_barang.append(jummlah_barang)
        print("---Barang berhasil ditambahkan!---\n")


    
    except ValueError:  
        print("input tidak valid.Silahkan masukan harga dan jumlah yang benar.")
        continue


#menghitung total belanjaan
subtotal = hitung_subtotal(daftar_nama_barang,daftar_jumlah_barang)
total_diskon, persen_diskon = hitung_diskon(subtotal)


# Menampilkan struk
tampilkan_struk(daftar_nama_barang, daftar_harga_barang, daftar_jumlah_barang, subtotal, total_diskon, persen_diskon)

   