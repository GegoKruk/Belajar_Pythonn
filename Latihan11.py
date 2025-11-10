#Latihan Operasi Assigment Dengan penyingkatan


#Contoh assigment
a = 15
print('Bilai a =',a)

#Jika dikombinasikan dengan operasi lainnya maka, 
b = a + 5 #Ini bsia juga tapi lama (Bisa Disingkat)
print("Nilai b = a + 5 =", b)
 
#Cara Menyingkat
#Dapat dilakukan ke semua Operasi Aritmatika & Operasi Bitwise

#Operasi Aritmatika
print(10*'-','Operasi Aritmatika',10*'-')
#1. Penjumlahan (+)
a += 3 
print("Nilai a += 3 =", a)

#2. Pengurangan (-)
a -= 3 
print("Nilai a -= 3 =", a)

#3. Perkalian (*)
a *= 3 
print("Nilai a *= 3 =", a)

#4. Pembagian (/)
a /= 3 
print("Nilai a /= 3 =", a)

#5. Eksponen/PANGKAT (**) 
a **= 2 
print("Nilai a **= 2 =", a)

#6. Modulus/Sisa Pembagian (%) 
a %= 6
print("Nilai a %= 6  =", a)

#7. Floor Division/Pengambilan nilai pembagi yang tidak bersisa (//)
a //= 1
print("Nilai a //= 1 =", a)


#Operasi Bitwise 
print(10*'-','Operasi Bitwise',10*'-')


#1. OR (|)
print(16*'-','OR',16*'-')
c = True
print('Nilai c = ', c)
c |= False
print('Nilai c |= False menjadi = ', c)
c = False
print('Nilai c = ', c)
c |= False
print('Nilai c |= False menjadi = ', c)


#2. AND (&)
print(15*'-','AND',16*'-')
c = True
print('Nilai c = ', c)
c &= False
print('Nilai c &= False menjadi = ', c)
c = False
print('Nilai c = ', c)
c &= False
print('Nilai c &= False menjadi = ', c)


#3. XOR (^)
print(15*'-','XOR',16*'-')
c = True
print('Nilai c = ', c)
c ^= False
print('Nilai c ^= False menjadi = ', c)
c = False
print('Nilai c = ', c)
c ^= False
print('Nilai c ^= False menjadi = ', c)

#4. Right Shift (>>)
print(13*'-','R.Shift',14*'-')

a = 0b00101001
print('nilai a =', a, 'dengan format', format(a,'08b'))
a >>= 1
print('nilai a >>= 1, nilai a menjadi =', format(a,'08b'))
a >>= 3
print('nilai a >>= 1, nilai a menjadi =', format(a,'08b'))

#4. Left Shift <<)
print(13*'-','R.Shift',14*'-')

b = 0b00000010
print('nilai a =', b, 'dengan format', format(b,'08b'))
b <<= 1
print('nilai a<<= 1, nilai b menjadi =', format(b,'08b'))
b <<= 3
print('nilai a<<= 1, nilai b menjadi =', format(b,'08b'))