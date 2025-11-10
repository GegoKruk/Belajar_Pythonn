#Latihan Imput User (STRING)
Data = input("Masukkan Kata = ")
print("Kata yang kamu input =", Data)
print("Tipe datanya adalah =", type(Data))

# Tipe data dari imput user adalah STRING (Selalu string)
#Jika ingin tipe data lainnnya, bisa pakai CASTING
print("===Contoh Input dengan Casting INTEGER===")
Data_Int = int(input("Masukkan angka = "))
print("Angka yang kamu ambil =", Data_Int)
print("Tipe datanya adalah =", type(Data_Int))

print("===Contoh input dengan Casting FLOAT===")
Data_Float = float(input("Masukkan angka = "))
print("Angka yang kamu ambil =", Data_Float)
print("Tipe datanya adalah =", type(Data_Float))

print("===Contoh input dengan Casting BOOLEN===")
Data_Bool = bool(str(input("Masukkan Value= ")))
print("Value yang kamu ambil =", Data_Bool)
print("Tipe datanya adalah =", type(Data_Bool))

