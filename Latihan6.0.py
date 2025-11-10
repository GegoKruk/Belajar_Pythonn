#Latihan Operasi Aritmatika
#Operasi Matematika (+,-,*,/)

Nilai_A = 20
Nilai_B = 5
print("Nilai A =", Nilai_A)
print("Nilai B =", Nilai_B)

#1. Penjumlahan (+)
print("===Penjumlahan===")
Hasil_jumlah = (Nilai_A + Nilai_B)
print("Nilai A + Nilai B =", Hasil_jumlah)

#2. Pengurangan (-)
print("===Pengurangan===")
Hasil_kurang = (Nilai_A - Nilai_B)
print("Nilai A - Nilai B =", Hasil_kurang)

#3. Perkalian (*)
print("===Perkalian===")
Hasil_kali = (Nilai_A * Nilai_B)
print("Nilai A * Nilai B =", Hasil_kali)

#4. Pembagian (/)
print("===Pembagian===")
Hasil_bagi = (Nilai_A / Nilai_B)
print("Nilai A / Nilai B =", Hasil_bagi)

#5. Eksponen/PANGKAT (**) 
print("===Pangkat===")
Hasil_pangkat = (Nilai_A ** Nilai_B)
print("Nilai A ** Nilai B =", Hasil_pangkat)

#6. Modulus/Sisa Pembagian (%) 
print("===Modulus===")
Hasil_modulus = (Nilai_A % Nilai_B)
print("Nilai A % Nilai B =", Hasil_modulus)

#7. Floor Division/Pengambilan nilai pembagi 
#yang tidak bersisa/Pembulatan kebawah (//)
print("===Floor Division===")
Hasil_floor = (Nilai_A // Nilai_B)
print(Nilai_A, "//", Nilai_B, "=", Hasil_floor)

#8. Prioritas Operasi (Operational Precedence)
# No. 1 = Simbol Kurung () 
# No. 2 = Eksponen **
# No. 3 = * / ** // %
# No. 4 = + - 

x = 2
y = 4
z = 6
 
Hasil_operasi_acak = x + y / z + z ** x + x + y + z 
print(x,"+",y,"/",z,"+",z,"**",x,"+",x,"+",y,"+",z,"=", Hasil_operasi_acak)

#Coba-caba aja nih
Berat_badan = float(input("Masukkan Berat Badanmu (kg) = "))
Tinggi_badan = float(input("Masukkan Tinggi Badanmu (m)= "))
Ideal = (Berat_badan/(Tinggi_badan**2))
print("survei membuktikan jeng jeng :", Ideal, "kg")

if Ideal >= 0 and Ideal < 19: 
    print("Kamu Kekurangan Berat Badan")
elif Ideal >= 19 and Ideal < 25:
    print("Kamu Normal (Ideal)")
elif Ideal >= 25 and Ideal < 30:
    print("Kamu Kelebihan Berat Badan")
elif Ideal > 30:
    print("Obesitas")
else:
    print("Nilai tidak valid")