#Belajar Casting
#Casting adalah kegiatan mengubah suatu tipe data ke tipe lainnnya
#Tipe data (int, float, bool, dan string)

##INTEGER (Angka)
print("====INTEGER====")
contoh_integer = 9000
print("Data :", contoh_integer, "  Tipe =", type(contoh_integer))

#Contoh merubah ke-tipe Float (Desimal)
ubahke_float = float(contoh_integer)
print("Data :", ubahke_float, "Tipe =", type(ubahke_float))
#Contoh merubah ke-tipe String (Huruf/Karakter)
ubahke_string = str(contoh_integer)
print("Data :", ubahke_string, "  Tipe =", type(ubahke_string))
#Contoh merubah ke-tipe Bool (Biner)
ubahke_bool = bool(contoh_integer) #AKAN FALSE JIKA NILAI INT = 0
print("Data :", ubahke_bool, "  Tipe =", type(ubahke_bool))


##FLOAT (Desimal)
print("====FLOAT====")
contoh_float = 0.0
print("Data :", contoh_float, "    Tipe =", type(contoh_float))

#Contoh merubah ke-tipe Integer (Angka)
ubahke_integer = int(contoh_float) #AKAN DIBULATKAN KE BAWAH
print("Data :", ubahke_integer, "    Tipe =", type(ubahke_integer))
#Contoh merubah ke-tipe String (Huruf/Karakter)
ubahke_string = str(contoh_float)
print("Data :", ubahke_string, "    Tipe =", type(ubahke_string))
#Contoh merubah ke-tipe Bool (Biner)
ubahke_bool = bool(contoh_float) #AKAN FALSE JIKA NILAI FLOAT = 0
print("Data :", ubahke_bool, "Tipe =", type(ubahke_bool))


##BOOL (Biner)
print("====BOOL====")
contoh_bool = False
print("Data =", contoh_bool, "Tipe =", type(contoh_bool))

#Contoh merubah ke-tipe Integer (Angka)
ubahke_integer = int(contoh_bool) #True = 1, False = 0
print("Data =", ubahke_integer, "    Tipe =", type(ubahke_integer))
#Contoh merubah ke-tipe String (Huruf/Karakter)
ubahke_string = str(contoh_bool)
print("Data =", ubahke_string, "Tipe =", type(ubahke_string))
#Contoh merubah ke-tipe Float (Desimal)
ubahke_float = float(contoh_bool) #True = 1.0, False = 0.0
print("Data =", ubahke_float, "  Tipe =", type(ubahke_float))


##STRING (Huruf/Karakter)
print("====STRING====")
contoh_string = ("10")
print("Data =", contoh_string, "  Tipe =", type(contoh_string))

#Contoh merubah ke-tipe Integer (Angka)
ubahke_integer = int(contoh_string) #Huruf gabisa di casting ke float (Angka bisa)
print("Data =", ubahke_integer, "  Tipe =", type(ubahke_integer))
#Contoh merubah ke-tipe Float (Desimal)
ubahke_float = float(contoh_string) #Huruf gabisa di casting ke float (Angka bisa)
print("Data =", ubahke_float, "Tipe =", type(ubahke_float))
#Contoh merubah ke-tipe Bool (Biner)
ubahke_bool = bool(contoh_string) #Selalu True, False jika variabel kosong (tidak bernilai/tidak ada isinya)
print("Data =", ubahke_bool, "Tipe =", type(ubahke_bool))