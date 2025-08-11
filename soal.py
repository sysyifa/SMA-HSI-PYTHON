# (1).= adalah operator penugasan (assignment), digunakan untuk memberi nilai ke sebuah variabel.
# == adalah operator perbandingan (comparison), digunakan untuk membandingkan dua nilai, apakah sama atau tidak.
#Contoh:# Penugasan (assignment)
#x = 5      # x sekarang bernilai 5

# Perbandingan (comparison)
#print(x == 5)   # True, karena x memang bernilai 5
#print(x == 10)  # False, karena x tidak bernilai 10

# (2.)Jawaban yang TIDAK VALID: c) 2x

# (3.) Jawaban: b) Program akan menampilkan 1010

# (4.)# Meminta pengguna memasukkan alas segitiga dan mengubahnya menjadi float
alas = float(input("Masukkan alas segitiga: "))
# Meminta pengguna memasukkan tinggi segitiga dan mengubahnya menjadi float
tinggi = float(input("Masukkan tinggi segitiga: "))
# Menghitung luas segitiga dengan rumus: 0.5 * alas * tinggi
luas = 0.5 * alas * tinggi
# Menampilkan hasil luas ke layar
print("Luas segitiga adalah:", luas)

#SOAL PERTEMUAN KE 4

#(1)
# Input jam kerja dan tarif per jam
jam = float(input("Masukkan jumlah jam kerja: "))
tarif = float(input("Masukkan tarif per jam: "))

if jam > 40:
    lembur = jam - 40
    upah = (40 * tarif) + (lembur * tarif * 1.5)
else:
    upah = jam * tarif

print("Pay:", upah)

#(2)
try:
    jam = float(input("Masukkan jumlah jam kerja: "))
    tarif = float(input("Masukkan tarif per jam: "))
    
    if jam > 40:
        lembur = jam - 40
        upah = (40 * tarif) + (lembur * tarif * 1.5)
    else:
        upah = jam * tarif

    print("Pay:", upah)

except:
    print("Error, please enter numeric input")

#(3)
try:
    skor = float(input("Masukkan skor (0.0 - 1.0): "))
    if skor < 0.0 or skor > 1.0:
        print("Bad score")
    elif skor >= 0.9:
        print("Grade: A")
    elif skor >= 0.8:
        print("Grade: B")
    elif skor >= 0.7:
        print("Grade: C")
    elif skor >= 0.6:
        print("Grade: D")
    else:
        print("Grade: F")
except:
    print("Error, please enter numeric input")
#(4)
tinggi_cm = int(input("Masukkan tinggi badan (cm): "))
usia = int(input("Masukkan usia: "))
didampingi_ortu = input("Apakah didampingi orang tua? (ya/tidak): ").lower() == "ya"

if tinggi_cm >= 150 and (usia > 12 or didampingi_ortu):
    print("Boleh Masuk")
else:
    print("Tidak Boleh Masuk")
 
