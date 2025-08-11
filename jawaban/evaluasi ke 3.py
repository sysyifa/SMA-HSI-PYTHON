
str_artikel = """Apa itu Sandbox IT HSI?
Sandbox IT HSI adalah program peningkatan kemampuan bidang IT yang disiapkan oleh Divisi IT HSI AbdullahRoy dalam rangka menyiapkan talenta digital untuk membantu pengembangan dakwah Yayasan HSI AbdullahRoy secara khusus dan dakwah islam di bidang IT secara umum.
Tahun 2025 menjadi tahun ke-4 penyelenggaraan program Sandbox, dimana para alumni programnya sudah berkontribusi pada projek-projek HSI Edu, HSI Sakinah, HSI BMT, Koperasi Syariah HSI Berbagi.
Para alumni juga bekerja di projek-projek IT di luar HSI. Semoga ilmu IT yang didapat dari peningkatan skill bersama program Sandbox IT HSI dapat bermanfaat untuk mencari penghidupan di dunia sekaligus mengharap pahala akhirat."""


str_artikel_clean = str_artikel.replace("?", "").replace(",", "").replace(".", "").replace("-", " ")

list_artikel = str_artikel_clean.split("\n")
panjang_list_artikel = len(list_artikel)
print(f"Panjang list artikel --> {panjang_list_artikel}")

index = 0
while index < panjang_list_artikel:
    print(f"Kalimat ke-{index} --> {list_artikel[index]}")
    index += 1


list_artikel_baru = []
for kalimat in list_artikel:
    if kalimat.strip() != "":
        list_artikel_baru.append(kalimat.strip())

panjang_list_artikel_baru = len(list_artikel_baru)
print(f"Panjang list artikel baru --> {panjang_list_artikel_baru}")

index = 0
while index < panjang_list_artikel_baru:
    print(f"Kalimat ke-{index} --> {list_artikel_baru[index]}")
    index += 1

str_artikel_baru = ""
for kalimat in list_artikel_baru:
    if len(str_artikel_baru) == 0:
        str_artikel_baru = kalimat
    else:
        str_artikel_baru += " " + kalimat

print(f"Artikel baru adalah:\n{str_artikel_baru}")

list_artikel_bersih = str_artikel_baru.split()
list_artikel_bersih.sort()
print(f"List artikel bersih sorted adalah\n{list_artikel_bersih}")

jumlah_kata = {}
for kata in list_artikel_bersih:
    if kata in jumlah_kata:
        jumlah_kata[kata] += 1
    else:
        jumlah_kata[kata] = 1

print(f"\nKata dan jumlahnya adalah\n{jumlah_kata}")

jumlah_kata_sorted = dict(sorted(jumlah_kata.items(), key=lambda item: item[1], reverse=True))
print(f"\nKata dan jumlahnya sorted adalah\n{jumlah_kata_sorted}")

print("\n---------------------------------")
print("| No | Kata            | Jumlah |")
print("---------------------------------")
no = 1
for kata, jumlah in jumlah_kata_sorted.items():
    print(f"| {no:>2} | {kata:<15} | {jumlah:>6} |")
    print("---------------------------------")
    no += 1
