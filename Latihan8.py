#Latihan Operasi Komparasi
#(>, <, >=, <=, ==, !=, is, is not)

a = 10
b = 9
print('Nilai a =', a)
print('Nilai b =', b)

#1. Lebih Dari (>)
tes = a > b
print("======Lebih Dari (>)")
print('Nilai',a,'>',b,'adalah =', tes)

#2. Kurang Dari (<)
print("======Kurang Dari (<)")
tes2 = a < b
print('Nilai',a,'<',b,'adalah =', tes2)

#3. Lebih Dari Sama Dengan (>=)
print("======Lebih Dari Sama Dengan (>=)")
tes3 = a >= b
print('Nilai',a,'>=',b,'adalah =', tes3)

#4. Kurang Dari Sama Dengan (<=)
print("======Kurang Dari Sama Dengan (<=)")
tes4 = a <= b
print('Nilai',a,'<=',b,'adalah =', tes4)

#5. Sama dengan (==) MEMBANDINGKAN OBJEK(Variabel) to LITERAL
print("======Sama Dengan (==) Object to Literal")
tes5 = a == 10 #(a adalah object(variabel)(ada nilai didalamnya)
tes6 = a == 5 #(10 dan 5 adalah literal, karena tidak ada nilai didalamnya hanya angka)
print('Nilai a ==',10,'adalah =', tes5)
print('Nilai a ==',5,'adalah =', tes6)

#6. Tidak Sama dengan (!=)
print("======Tidak Sama Dengan (!=) Object to Literal")
tes7 = a != 10 
tes8 = a != 5 
print('Nilai a !=',10,'adalah =', tes7)
print('Nilai a !=',5,'adalah =', tes8)

#7. is (sebagai komparasi object identity) MEMBANDINGKAN O to O
print("======Komparasi Object Identity (is) Object to Object")
a = 100
b = 20
print('Nilai a =', a, ',id =', hex(id(a)))
print('Nilai b =', b, ',id =', hex(id(b)))

tes9 = a is b
print('Nilai a is b adalah', tes9)

'''cek bila dibandingkan dengan literal'''
#tes10 = a is 5
#print('Nilai a =', a, '= 5 =', tes10)
'''akan warning karena berbandingan tidak senilai (O to L)'''

#8. is not (sebagai komparasi object identity) MEMBANDINGKAN O to O
print("======Komparasi Object Identity (is not) Object to Object")
a = 200
b = 220
print('Nilai a =', a, ', id =', hex(id(a)))
print('Nilai a =', b, ', id =', hex(id(b)))

tes10 = a is not b
print('Nilai a is not b adalah', tes10)