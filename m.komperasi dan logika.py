#episode latihan kompeerasi dan logika

# membuat gabungan area rentang dari angka


#++++++3---------10+++++++++


inputUser = float(input("masukan angka yang bernilai\n kurang dari 3 \n atau \n lebih besar dari 10\n:"))

#++++3------------
# memeriksa angka kurang dari 3
isKurangDari = (inputUser < 3)
print("kurang dari 3 =",  isKurangDari)

#----------10++++++++
#memeriksa angka lebih dari 10
islebihdari = (inputUser > 10)
print("lebih dari 10 = ",islebihdari)


#++++++3----------10+++++++++
iscorrect = isKurangDari or islebihdari
print("angka yang anda masukan:" ,iscorrect)

#------3+++++++10-------
#kasus irisan
print("\n",10*"=","\n")
inputUser = float(input("masukan angka yang bernilai\n lebih dari 3 \n atau \nkurang  dari 10\n:"))

# -----3+++++++++++
# lebih dari 3
islebihdari = inputUser >3
print("lebih dari 3 =",islebihdari)

#+++++++++++10-------
#kurang dari 10
isKurangDari = inputUser < 10
print("kurang dari 10 =",isKurangDari)

#--------3++++++++10-------
iscorrect = isKurangDari and islebihdari
print("angka yang anda masukan:" ,iscorrect)

