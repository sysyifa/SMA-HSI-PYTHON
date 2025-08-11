# TUGAS
print("=====================================")
print("     SELAMAT DATANG DI MINI KASIR     ")
print("=====================================\n")


nama_barang_1 = input("Masukkan nama barang pertama: ")
harga_1 = float(input(f"Masukkan harga {nama_barang_1}: "))
jumlah_1 = int(input(f"Masukkan jumlah {nama_barang_1}: "))

nama_barang_2 = input("\nMasukkan nama barang kedua: ")
harga_2 = float(input(f"Masukkan harga {nama_barang_2}: "))
jumlah_2 = int(input(f"Masukkan jumlah {nama_barang_2}: "))


total_1 = harga_1 * jumlah_1
total_2 = harga_2 * jumlah_2
subtotal = total_1 + total_2


jumlah_diskon = 0.0

if subtotal >= 200000:
    jumlah_diskon = 0.2 * subtotal
elif subtotal >= 100000:
    jumlah_diskon = 0.1 * subtotal
else:
    jumlah_diskon = 0.0

total_akhir = subtotal - jumlah_diskon


print("\n========== STRUK PEMBAYARAN ==========")
print(f"{nama_barang_1} x {jumlah_1} = Rp {total_1:,.2f}")
print(f"{nama_barang_2} x {jumlah_2} = Rp {total_2:,.2f}")
print("--------------------------------------")
print(f"Subtotal       : Rp {subtotal:,.2f}")
print(f"Diskon         : Rp {jumlah_diskon:,.2f}")
print(f"Total Akhir    : Rp {total_akhir:,.2f}")
print("======================================")
print("     Terima kasih telah berbelanja!    ")
print("======================================")
