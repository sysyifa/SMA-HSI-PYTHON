

def buat_email(nama_pengguna, domain="coding.com"):
    return f"{nama_pengguna.lower()}@{domain.lower()}"

print("Latihan 1:")
print(buat_email("Budi"))                 # Output: budi@coding.com
print(buat_email("Ani", "belajar.id"))   # Output: ani@belajar.id
print()


def kirim_paket(barang, tujuan, berat_kg, asuransi=False, express=False):
    print(f"Mengirim {barang} ke {tujuan} seberat {berat_kg}kg. Express: {express}, Asuransi: {asuransi}")

print("Latihan 2:")
kirim_paket(barang="Buku", tujuan="Bandung", berat_kg=2, express=True)
print()

def analisis_daftar(angka_list):
    """
    Menganalisis daftar angka.

    Args:
        angka_list (list): Daftar angka yang ingin dianalisis.

    Returns:
        tuple: Total jumlah angka, jumlah elemen, dan nilai rata-rata.
    """
    total = sum(angka_list)
    jumlah_elemen = len(angka_list)
    rata_rata = total / jumlah_elemen if jumlah_elemen > 0 else 0
    return total, jumlah_elemen, rata_rata

print("Latihan 3 & 4:")
angka = [10, 20, 30, 40, 50]
total, jumlah, rata2 = analisis_daftar(angka)
print(f"Total: {total}, Jumlah Elemen: {jumlah}, Rata-rata: {rata2:.2f}")
print()

luas_lingkaran_lambda = lambda radius: 3.14159 * (radius ** 2)

print("Latihan 5:")
print(f"Luas lingkaran (r=7): {luas_lingkaran_lambda(7):.2f}")
