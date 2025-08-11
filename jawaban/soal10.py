#(1): Standarisasi Judul
#Buat program yang meminta pengguna memasukkan judul buku yang mungkin diketik dengan huruf
#besar/kecil yang acak (misal: "aLaDiN dan LaMPu aJAib"). Programmu harus membersihkan spasi ekstra di
#awal/akhir dan mengubahnya ke format Title Case yang benar

judul = input("masukan judul buku:")

judul = judul.strip()

judul_bersih = judul.title()

print ("judul yang sudah distandarisasi:", judul_bersih)

#(2)Validasi Email Sederhana
#Buat program yang meminta pengguna memasukkan alamat email. Program harus melakukan dua
#pengecekan sederhana:
#. Apakah email mengandung karakter @? (Gunakan find() atau operator in).
#. Apakah email diakhiri dengan .com atau .co.id? (Gunakan .endswith()).
#Cetak pesan "Email valid" atau "Email tidak valid" berdasarkan hasil pengecekan.


email = input("masukan alamat email: ")

ada_at = '@' in email #➜ Mengecek apakah ada karakter @ di dalam email.
#Kalau tidak ada, jelas itu bukan email

akhir_valid = email.endswith('.com') or email.endswith('.co.id') #➜ Mengecek apakah email berakhir dengan “.com” atau “.co.id”.
#Ini umum digunakan di alamat email Indonesia.



if ada_at and akhir_valid: #➜ Mengecek dua syarat di atas:Ada @ Diakhiri dengan .com atau .co.id
    print("Email valid")
else:
    print("Email tidak valid")

#(3)Sensor Kata
#Buat program yang memiliki sebuah kalimat dan sebuah kata yang ingin disensor. Program harus mengganti
#semua kemunculan kata terlarang itu dengan tanda bintang ***.
#Contoh: kalimat = "Harga tiketnya sangat mahal.", kata_sensor = "mahal".
#Output yang diharapkan: "Harga tiketnya sangat ***."

kalimat = "Harga tiketnya sangat mahal."
kata_sensor = "mahal"

# Ganti kata yang disensor dengan ***
kalimat_sensor = kalimat.replace(kata_sensor, "***")

print("Hasil sensor:", kalimat_sensor)
 #(4) Akronim Generator
#Buat program yang meminta pengguna memasukkan sebuah nama organisasi yang panjang (misal: "Badan
#Usaha Milik Negara"). Program harus:
#. Memecah input menjadi list kata-kata.
#. Mengambil huruf pertama dari setiap kata.
#. Menggabungkan huruf-huruf pertama tersebut menjadi satu string akronim dalam huruf kapital.
# Akronim Generator

# Meminta input dari pengguna
nama_organisasi = input("Masukkan nama organisasi yang panjang: ")

# Memecah input menjadi list kata-kata
kata_kata = nama_organisasi.split()

# Mengambil huruf pertama dari setiap kata dan menggabungkannya jadi akronim
akronim = ""
for kata in kata_kata:
    akronim += kata[0].upper()

# Menampilkan hasil
print("Akronim:", akronim)

 
#(5)

judul = input("Masukkan judul artikel: ")

# Ubah ke huruf kecil
judul = judul.lower()

# Ganti spasi dengan tanda hubung
slug = judul.replace(" ", "-")


slug_bersih = ""# Bonus: Hapus semua karakter selain huruf, angka, dan tanda hubung
for karakter in slug:
    if karakter.isalnum() or karakter == "-":
        slug_bersih += karakter

print("Slug URL:", slug_bersih)


