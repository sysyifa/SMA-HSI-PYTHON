#(1)Membuat Log Sederhana
#Buat program yang berfungsi sebagai buku catatan (log).
#. Buka file bernama log_kegiatan.txt dalam mode append ('a').
#. Minta pengguna memasukkan sebuah kegiatan yang baru saja mereka lakukan.
#. Tulis input dari pengguna tersebut ke dalam file log_kegiatan.txt.
#. Pastikan setiap entri log berada di baris baru.
#Jalankan program ini beberapa kali untuk menambahkan beberapa entri log.

def buat_log():
    #membuka file  log_kegiatan.txt dalam mode append
   with open('log_kegiatan.txt', 'a') as file:
      #meminta pengguna memasukan kegiatan 
      kegiatan = input("masukan kegiatan yang baru saja anda lakukan:")
      #menulis kegiatan ke dalam file ,di akhiri dengan baris baru
      file.write(kegiatan + '\n')
print("kegiatan telah di catat.")
   
#menjalankan fungsiini beberpa kali  untuk menmbahkan beberapa entri log
jumlah_entri = int(input("berapa banyak entri yang ingin anda tambahkan?"))
for _ in range(jumlah_entri):
   buat_log()


#(2)Latihan 2: Salin File
#Buat program yang menyalin isi dari satu file ke file lain.
# Buat file sumber bernama sumber.txt dan isi dengan beberapa baris teks.
#. Program harus membuka sumber.txt dalam mode baca ('r').
#. Program harus membuka file tujuan bernama salinan.txt dalam mode tulis ('w').
#. Baca isi dari sumber.txt (bisa dengan .read() karena kita menyalin semuanya) dan tulis ke

#membuat file sumber bernama sumber.text dan menulis beberapa baris teks
# Membuat file sumber bernama sumber.txt dan menulis beberapa baris teks
with open('sumber.txt', 'w') as file_sumber:
    file_sumber.write("Ini adalah baris pertama.\n")
    file_sumber.write("Ini adalah baris kedua.\n")
    file_sumber.write("Ini adalah baris ketiga.\n")

# Membuka sumber.txt dalam mode baca ('r') dan salinan.txt dalam mode tulis ('w')
with open('sumber.txt', 'r') as file_sumber:
    isi = file_sumber.read()  # Membaca isi dari sumber.txt

with open('salinan.txt', 'w') as file_salinan:
    file_salinan.write(isi)  # Menulis isi ke salinan.txt

print("Proses penyalinan selesai.")

#(3)Hapus File dengan Aman
#Buat program yang:
#. Meminta pengguna memasukkan nama file yang ingin dihapus.
#. Menggunakan os.path.exists() untuk mengecek apakah file tersebut benar-benar ada.
#. Jika ada, program harus meminta konfirmasi sekali lagi (misal: "Anda yakin ingin menghapus [nama
#file]? (y/n)").
#. Jika pengguna mengetik 'y', gunakan os.remove() untuk menghapus file dan cetak pesan sukses.
#. Jika pengguna mengetik selain 'y' atau jika file tidak ada, cetak pesan yang sesuai

import os

def hapus_file_aman():
    # Meminta input nama file dari pengguna
    nama_file = input("Masukkan nama file yang ingin dihapus: ")
    
    # Mengecek apakah file tersebut ada
    if not os.path.exists(nama_file):
        print(f"File '{nama_file}' tidak ditemukan.")
        return
    
    # Meminta konfirmasi penghapusan
    konfirmasi = input(f"Anda yakin ingin menghapus '{nama_file}'? (y/n): ")
    
    # Melakukan penghapusan jika pengguna mengetik 'y'
    if konfirmasi.lower() == 'y':
        try:
            os.remove(nama_file)
            print(f"File '{nama_file}' berhasil dihapus.")
        except PermissionError:
            print("Error: Anda tidak memiliki izin untuk menghapus file ini.")
        except Exception as e:
            print(f"Error: {str(e)}")
    else:
        print("Penghapusan dibatalkan.")

# Menjalankan fungsi
hapus_file_aman()



