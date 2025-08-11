#(1)

count = 10
while count > 0:
    print(count)
    count -= 1
print("Blastoff!")


#(2)
angka_rahasia = 7

while True:
    tebakan = int(input("tebak angka (1-10):"))
    
    if tebakan == angka_rahasia:
        print ("selamat,tebakan anda benar!")
        break
    else:
        print("salah,coba lagi!")

print ("terimakasih sudah bermain!")

#(3)
total = 0
count = 0


while True:
    user_input = input("masukan angka atu 'done'untuk selesai: ")

    if user_input.lower() == "done":
        break

    try:
        angka = float(user_input)
        total += angka
        count += 1

    except ValueError:
        print ("input tidak valid")
        continue


if count > 0:
    rata_rata = total / count
    print ("total:",total)
    print ("jumlah angka:",count)
    print ("rata_rata:",rata_rata)

else:
    print("tidak ada angka yang di masukan.")







