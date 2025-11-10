#Latihan Cara Buat String (Str)

data = 'Ini adalah string' #(Kumpulan Karakter /huruf)
print(data)

#. Cara membuat String

#1. Menggunakan single quote
data = 'Menggunakan singel quote'
print(data)

#2. Menggunakan double quote
data = "Menggunakan singel quote"
print(data)

#3. Menggabungkan single dan double
print('"Halo semuanya, perkenalkan nama saya Gega Ramadhan"')
print("'Apa kabarmu hari ini?'")
print("Assalamua'alaikum")
print("Hari ini adalah hari Juma'at")

#4. Menggunakan tanda \ (backslash)
#=>> Mengubah ' menjadi string 
print('mari sholat juma\'at') #agar tidak membingungkan program
print('g\'day, isnn\'t it?')

#=>> Backslash (\\) 
print('D:\\GEGA\\GAME\\Euro Truck Simulator 2')

#=>> Tab (\t)
print('Gega mengantar dia ke \t\t sekolah') #(menjadi jauh)

#=>> Backspace (\b) 
print('Gega \bberdekatan')

#=>> Newline/Enter (\n, \r\n)
print('Kalimat pertama.\nKalimat kedua.') #=>> lF (Line Feed)
print('Kalimat pertama.\r\nKalimat kedua.') #=>> CRLF (Line Feed Carriage Return)

#5. Sting Literal (raw)
print('C:\new folder') #akan salah karena ada (\n) sehingga meng-enter
print('C:\\new folder') #Bisa begini cuma susah kalau banyak

    #Menggunakan Raw String
print(r'Gega \n makan tahu bulat')

#6. Multiline Literal String
print('''
Nama  : Gega Ramadhan
Kelas : 12 C Otw Kuliah
Tgl Lahir : 17 Oktober 2006
''')

#7. Multiline Literal String dan Raw
print(r'''
Halo Guys/perkenalkan/aku dari bantul
Aku menyimpan di folder C:\Gega\Karya\Python
"Belajarlah yang tekun sampai sukses dan dapet gaji gede," Kata ibuku.
''')
