#Operasi Logika Atau Boolean
#NOT, OR, AND, dan XOR(^)


#NOT (BUKAN) Kebalikan
print('===NOT===')
a = True
b = not a
print('Nilai a =', a)
print('-----------------NOT')
print('Nilai c =', b)


#OR (ATAU) bernilai BENAR jika salah satu/keduanya BENAR 
print('===OR===')
a = True
b = True
c = a or b
print(a,' OR',b,' =',c)
a = True
b = False
c = a or b
print(a,' OR',b,'=',c)
a = False
b = True
c = a or b 
print(a,'OR',b,' =',c)
a = False
b = False
c = a or b
print(a,'OR',b,'=',c)

#Berlaku untuk 3 Variabel atau lebih (Aturan tetap sama)
print('---------------------------------Contoh 3 variabel')
a = False
b = False
c = True #Nilai ini yang membuat BENAR (salah satu BENAR = semua BENAR)
d = a or b or c
print(a,'OR',b,'OR',c,'=',d)


#AND (dan) bernilai SALAH jika salah satu/Keduanya SALAH
print('===AND===')
a = True
b = True
c = a and b
print(a,' AND',b,' =',c)
a = True
b = False
c = a and b
print(a,' AND',b,'=',c)
a = False
b = True
c = a and b 
print(a,'AND',b,' =',c)
a = False
b = False
c = a and b
print(a,'AND',b,'=',c)

#Berlaku untuk 3 Variabel atau lebih (Aturan tetap sama)
print('---------------------------------Contoh 3 variabel')
a = True
b = True
c = False #Nilai ini yang membuat SALAH (salah satu SALAH = semua SALAH)
d = a and b and c 
print(a,'AND',b,'AND',c,'=',d)


#XOR (^) Bernilai BENAR jika salah satu BENAR
print('===XOR===')
a = True
b = True
c = a ^ b
print(a,' XOR',b,' =',c)
a = True
b = False
c = a ^ b
print(a,' XOR',b,'=',c)
a = False
b = True
c = a ^ b 
print(a,'XOR',b,' =',c)
a = False
b = False
c = a ^ b
print(a,'XOR',b,'=',c)

#Berlaku untuk 3 Variabel atau lebih (Aturan tetap sama)
print('---------------------------------Contoh 4 variabel')
a = True
b = True
c = False 
e = True
d = a ^ b ^ c
print(a,'XOR',b,'XOR',c,'XOR',e,'=',d) 