def salam_pembuka():
    print("==============================")
    print("Selamat Datang di Program Saya!")
    print("==============================")

# Memanggil fungsi beberapa kali
salam_pembuka()
salam_pembuka()
def info_cuaca(kota, cuaca):
    print(f"Cuaca di kota {kota} hari ini {cuaca}.")

# Contoh pemanggilan
info_cuaca("Jakarta", "berawan")
info_cuaca("Bandung", "cerah")
def kubik(angka):
    return angka ** 3

# Memanggil fungsi dan menyimpan hasilnya
hasil_kubik = kubik(4)
print(hasil_kubik)
def hitung_diskon(harga_awal, persen_diskon):
    jumlah_diskon = harga_awal * (persen_diskon / 100)
    harga_akhir = harga_awal - jumlah_diskon
    return harga_akhir

# Input dari pengguna
harga = float(input("Masukkan harga barang: "))
diskon = float(input("Masukkan persentase diskon: "))

# Hitung dan tampilkan hasil
harga_setelah_diskon = hitung_diskon(harga, diskon)
print(f"Harga akhir setelah diskon adalah: {harga_setelah_diskon}")
def fahrenheit_ke_celsius(temp_f):
    return (temp_f - 32) * 5/9

# Memanggil fungsi dan mencetak hasil
suhu_celsius = fahrenheit_ke_celsius(98.6)
print(f"Suhu dalam Celsius: {suhu_celsius}")
