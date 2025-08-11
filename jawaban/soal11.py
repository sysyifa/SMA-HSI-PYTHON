#(1)

# Meminta nama file dari pengguna
nama_file = input("Masukkan nama file (contoh: puisi.txt): ")

try:
    # Membuka file dengan mode 'r' (read/membaca)
    with open(nama_file, 'r') as file:
        # Membaca setiap baris di dalam file
        for baris in file:
            # Mencetak baris dalam format huruf kapital
            print(baris.upper().strip())
except FileNotFoundError:
    print("File tidak ditemukan. Pastikan nama file benar.")

#(2)
# Meminta nama file dari pengguna
nama_file = input("Masukkan nama file (contoh: mbox-short.txt): ")

# Inisialisasi variabel untuk menghitung total dan jumlah data
total = 0
jumlah = 0

try:
    # Buka file secara aman
    with open(nama_file, 'r') as file:
        for baris in file:
            # Cek apakah baris diawali dengan "X-DSPAM-Confidence:"
            if baris.startswith("X-DSPAM-Confidence:"):
                # Ambil bagian angka setelah tanda ":"
                angka_str = baris[20:].strip()  # atau bisa juga pakai split(':')[1]
                angka = float(angka_str)        # ubah ke float
                total += angka                  # tambahkan ke total
                jumlah += 1                     # hitung jumlah data

    # Setelah semua baris dibaca, hitung rata-rata
    if jumlah > 0:
        rata_rata = total / jumlah
        print(f"Rata-rata Spam Confidence: {rata_rata:.4f}")
    else:
        print("Tidak ada baris yang cocok.")

except FileNotFoundError:
    print("File tidak ditemukan. Pastikan nama file benar.")

#(3)
# Meminta nama file dari pengguna
nama_file = input("Masukkan nama file: ")

# Cek apakah pengguna mengetik 'na na boo boo'
if nama_file.lower() == "na na boo boo":
    print("NA NA BOO BOO TO YOU - You have been punk'd!")
else:
    try:
        # Buka file dan baca isinya
        with open(nama_file, 'r') as file:
            for baris in file:
                print(baris.upper().strip())
    except FileNotFoundError:
        print("File tidak ditemukan. Pastikan nama file benar.")



#duh masih pusing nih heheheheh
