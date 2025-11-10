###Operator dalam bentuk methods

##1. Merubah case dari string
print('\n')
print('Merubah Case di String'.center(50,'='))
contoh = 'Kamu bisa diam ga sih?'

#Normal
print('Jika normal :', contoh)

#Uppercase (.upper())
contoh = contoh.upper()
print('Jika uppercase :', contoh)

#Lowercase (.lower())
contoh = contoh.lower()
print('Jika lowercase :', contoh)

#Title (.title())
contoh = contoh.title()
print('Jika Title :', contoh)

#Capitalize (.capitalize())
contoh = contoh.capitalize()
print('Jika Capitalize :', contoh)

#Coba
contoh1 = 'AkU MaU PerGI ke BaNtuL'
contoh1 = contoh1.lower()
print('Jika di benarkan :', contoh1)


##2. Pengecekan dengan isX methode
print('\n')
print('Pengecekan dengan isX methode'.center(50,"="))

# islower (full huruf kecil)
kata = 'indonesiamerdeka1945'
apakah_lower = kata.islower() #hasilnya bool
print(kata,'is lower =',apakah_lower)
# islower (full huruf besar)
apakah_upper = kata.isupper() #hasilnya bool
print(kata,'is upper =',apakah_upper)
# isalpha (full kata & tidak kosong)
apakah_alpha = kata.isalpha() #hasilnya bool
print(kata,'is alpha =',apakah_alpha)
#isspace() (yg ada kosongnya, spasi, newline, tab)
apakah_isspace = kata.isspace()
print(kata,'is space =', apakah_isspace)
#isalnum() (Angka dan hufur) (alphabet & numeric)
apakah_isalnum = kata.isalnum()
print(kata,'is alnum =', apakah_isalnum)
#isdecimal() (Angka saja)

#istitle() (Semua kata dibulai dengan huruf besar)
coba_judul = 'The Psychology Of Money'
apakah_istitle = coba_judul.istitle()
print(coba_judul, 'is title =', apakah_istitle)


##3. Pengecekan Komponen
print('\n')
print('Pengecekan Komponen'.center(50,"=")) 

# startswith() 
cek_start = 'Gega Ramadhan'.startswith('Gega')
print('Gega Ramadhan Start with =', cek_start)

# endswith()
cek_end = 'Gega Ramadhan'.endswith('Ramadhan')
print('Gega Ramadhan end with =', cek_end)


##4. Penggabungan Komponen
print('\n')
print('Penggabungan Komponen'.center(50,"="))

# join()
data = ['Gega','Ramadhan','17','Oktober','2006']
gabungan = ','.join(data) #cara bacanya dari kiri 
            #koma menggabungkan(join) data
print(data)
print(gabungan)

gabungan1 = ' '.join(data) #coba pakai spasi
print(gabungan1)

# split()
gabungan = 'Gega Ramadhan 17 Oktober 2006'
print(gabungan.split(' ')) #data di split dengan spasi, tergantung kebutuhan

#5. Alokasi Karakter
# rjust() Right justify
data = 'Gue Otw dulu yee!'.rjust(30)
print("'",data,"'")

# ljust() Left justify
data = 'Gue Otw dulu yee!'.ljust(30)
print("'",data,"'")

# center() Tengah2
data = 'Gue Otw dulu yee!'.center(30,"=")
print("'",data,"'")

# Strip() Kebalikan dari center/emghilangkan kanan kiri
data = 'Gue Otw dulu yee!'.strip("=")
print("'",data,"'")