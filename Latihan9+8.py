#Latihan Kombinasi Part 8 dan 9
#Latihan Kombinasi Antara Operasi Komparasi (>, <, >=, <=, 
# ==, !=, is, is not) dan Operasi Logika Mtk (NOT, AND, OR, XOR)

#Menyelesaikan masalah agar input user menjadi true
#SOAL 1. ++++++++++++7---------------16++++++++++
print(30*'=')
print('Operasi Logika OR (Jika salah satu/keduanya benar maka benar)')
print(30*'=')

user = float(input('Masukkan nilai yang\nkurang dari 7\natau\nlebih dari 16 : '))

#Syntax dibawah bertujuan cek apakah benar ++++++++++++7
nilai_kurdr7 = (user < 7)
print('Nilai kamu :', nilai_kurdr7, '< 7')

#Syntax dibawah bertujuan cek apakah benar 16+++++++++++
nilai_lebdr16 = (user > 16)
print('Nilai kamu :', nilai_lebdr16, '> 16')

hasil = nilai_kurdr7 or nilai_lebdr16
print('Jadi, nilai yang kamu masukkan :', hasil)

#SOAL 2. -----------25++++++++++88------------
print(30*'=')
print('Operasi Logika AND (Jika salah satu/keduanya salah maka salah)')
print(30*'=')

user2 = float(input('Masukkan nilai yang berada\ndi antara 25 dan 88 : '))
nilai_lebdr25 = (user2 >= 25)
print('Nilai kamu : ', nilai_lebdr25)
nilai_kurdr88 = (user2 <= 88)
print('Nilai kamu : ', nilai_kurdr88)
hasil = nilai_lebdr25 and nilai_kurdr88
print('Nilai yang kamu masukkan : ', hasil)

#SOAL 3. -----0+++++5-----8+++++11-----
print(30*'=')
user = float(input('Masukkan nilai yang berada diantara\n(0 dan 5)\natau\n(8 dan 11) : '))

nilai_lebdr0 = (user >= 0)
nilai_kurdr5 = (user <= 5)
hasil1 = nilai_lebdr0 and nilai_kurdr5

nilai_lebdr8 = (user >= 8)
nilai_kurdr11 = (user <= 11)
hasil2 = nilai_lebdr8 and nilai_kurdr11

hasil_akhir = hasil1 or hasil2
print('Nilai yang kamu input adalah :', hasil_akhir)


#SOAL 4. +++++0-----5+++++8-----11+++++
print(30*'=')
user = float(input('Masukkan nilai yang\n(kurang dari 0)\natau\n(lebih dari 5 dan kurang dari 8),\natau\n(lebih dari 11) : '))

nilai_kurdr0 = (user < 0)

nilai_lebdr2 = (user > 5)
nilai_kurdr8 = (user < 8)
hasil = nilai_lebdr2 and nilai_kurdr8

nilai_lebdr11 = (user > 11)

hasil_akhir2 = nilai_kurdr0 or hasil or nilai_lebdr11
print('Nilai yang kamu masukkan :', hasil_akhir2)
