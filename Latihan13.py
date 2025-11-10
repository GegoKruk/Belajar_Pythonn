#Operasi dan Manipulasi String

#1. Menyanmbung String (Concatenate)
nama_depan = "Gega"
nama_akhir = "Ramadhan"

nama_lengkap = nama_depan + " " + nama_akhir
print(nama_lengkap)

#2. Menghitung panjang string (Banyak Komponen) #Spasi dihitung
panjang_string = len(nama_lengkap)
print('Panjang dari ' + nama_lengkap + ' = ' + str(panjang_string))

#3. Operator untuk string
#==> Cek apakah ada komponen tertnetu dalam char(character) 
d = 'd'
apakahada = d in nama_lengkap
print('Ada', d, 'di', nama_lengkap,'=', (str(apakahada)))

A = 'A'
apakahada = A in nama_lengkap
print('Ada', A, 'di', nama_lengkap,'=', (str(apakahada)))

Gega = 'Gega'
apakahada = Gega in nama_lengkap
print('Ada', Gega, 'di', nama_lengkap,'=', (str(apakahada)))

Gega = 'Gega'
apakahada = Gega not in nama_lengkap
print(Gega, 'tidak ada di', nama_lengkap,'=', (str(apakahada)))

#=>> Mengulang string
print('sebutkan wk 12 kali =', 12*'wk')

#==>> Indexing (mengetahui suatu huruf berada di posisi berapa sesuai kebutuhan)
#index mulai dari 0, dari kiri #kalau biner index mulai dari kanan

print('index ke-0 =', nama_lengkap[0])
print('index ke-1 =', nama_lengkap[1])
print('index ke-12 =', nama_lengkap[12])
print('index ke-(-1) =', nama_lengkap[-1]) #Minus Sama aja dari akhir
print('index ke-(-12) =', nama_lengkap[-12]) 

#index range (:)
print('index ke-(0:6) =', nama_lengkap[0:6]) 
print('index ke-(4:9) =', nama_lengkap[4:9]) 

#index range berjarak (0 : indek akhir : jarak(beda))
print('index ke-(0:13:2) =', nama_lengkap[0:13:2]) 

#Melihat karakter huruf paling kecil atau besar (ASCII CODE)
#American Standard Code for Information Interchange

#ASCII CODE paling kecil (min)
print('paling kecil =' + min(nama_lengkap))
#ASCII CODE paling besar (max)
print('paling besar =' + max(nama_lengkap))

#Melihat ASCII CODE benran lebih besar atau kecil melalui angka ord("Karakter")
coba_tes = ord("G")
print('ASCII code untuk G adalah =', str(coba_tes))
coba_tes = ord ("n")
print('ASCII code untuk n adalah =', str(coba_tes))

#Mengetahui apa isi ASCII CODE (chr)
coba_asci_random = 177
print('ASCII CODE', coba_asci_random,'adalah =', chr(coba_asci_random))

#Operator dalam bentuk Method
kalimat = 'Gega Ramadhan pengen kuliah di UPN "Veteran" Yogyakarta jurusan Teknik Informatika'
cek = "a"
jumlah = kalimat.count(cek)

print('Jumlah huruf', cek, 'adalah =', jumlah)
