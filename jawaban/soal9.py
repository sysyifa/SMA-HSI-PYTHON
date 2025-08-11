#(1)
s = "Belajar python itu menyenangkan"

# Ambil dan cetak karakter pertama
print("karakter pertama:", s[0])

# Ambil dan cetak karakter terakhir menggunakan indexing negatif
print("karakter terakhir:", s[-1])

# Ambil dan cetak karakter spasi pertama (di indeks 7)
print("karakter spasi pertama (indeks 7):", s[7])

#(2)
print(s[8:14])

print(s[19:])

print(s[0:7])

#(3)

kata = input("masukan sebuah kata:  ")

kata_terbalik = kata[::-1]

print("kata yang di balik:", kata_terbalik)

if kata == kata_terbalik:
    print("ini adalah palindrom!")

else:
    print("ini bukan palindrom.")

#(4)
"BPrOaGikRtoAdMiItMuINtuGhpPyYcThHoOnN"

kalimat = "BPrOaGikRtoAdMiItMuINtuGhpPyYcThHoOnN"

kode_rahasia = kalimat[::3]

print ("kode rahasia:", kode_rahasia)

#(5)
nama_salah = "dUDI sANTOSO"

# Ambil bagian "UDI" → index 1 sampai 3 (karena 4 tidak ikut)
# Kita tahu hurufnya besar, jadi kita ketik versi kecilnya langsung: "udi"
nama_depan = "B" + "udi"

# Ambil bagian belakang "ANTOSO" dari index 6 ke seterusnya
# Lalu ubah ke kecil: "antoso"
nama_belakang = "S" + "antoso"

# Gabungkan
nama_benar = nama_depan+ " " +nama_belakang

print(nama_benar)

