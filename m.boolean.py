#operasi logika atau boolean

# not , or , and ,oxr

# NOT
print ('=====NOT====')
a = False
c = not a
print ('data a =', a)
print ('--------------NOT')
print ('data c =',c)

# OR = jika salah satu true maka hasilnya adalah true
print ('=====OR====')
a = False
b = False
c = not a
print (a,'OR',b,'=',c)
a = True
b = False
c = not a
print (a,'OR',b,'=',c)
a = False
b = True
c = not a
print (a,'OR',b,'=',c)
a = True
b = True
c = not a
print (a,'OR',b,'=',c)

# AND = jika dua buah nilai true maka hasilnya akan true
print ('=====AND====')
a = False
b = False
c = a and b
print (a,'AND',b,'=',c)
a = True
b = False
c =a and b
print (a,'AND',b,'=',c)
a = False
b = True
c =a and b
print (a,'AND',b,'=',c)
a = True
b = True
c =a and b
print (a,'AND',b,'=',c)

# OXR = akan true jika salah satu true , sisanya false
print ('=====OXR====')
a = False
b = False
c = a ^ b
print (a,'OXR',b,'=',c)
a = True
b = False
c = a ^ b
print (a,'OXR',b,'=',c)
a = False
b = True
c = a ^ b
print (a,'OXR',b,'=',c)
a = True
b = True
c = a ^ b
print (a,'OXR',b,'=',c)
