# Tipe Data
# 1. Angka (Integer/int)
contoh_integer = 150
print("Data = ", contoh_integer)
print("Data di atas bertipe = ", type(contoh_integer))

# 2. Anka Desimal (Float)
contoh_float = 20.5
print("Data = ", contoh_float)
print("Data di atas bertipe = ", type(contoh_float))

# 3. Huruf/Karakter (String/str)
contoh_string = "Aku Bermain Game Online"
print("Data = ", contoh_string)
print("Data di atas bertipe = ", type(contoh_string))

# 4. Biner (True/False)
contoh_biner = True
print("Data = ", contoh_biner)
print("Data di atas bertipe = ", type(contoh_biner))

#5. Bilangan Complex
contoh_Complex = complex(5,6)
print("Data = ", contoh_Complex)
print("Data di atas bertipe = ", type(contoh_Complex))

#6. Tipe Data dari Bahasa C
from ctypes import c_double
contoh_c_double = c_double(1312736173.1823891624)
print("Data = ", contoh_c_double)
print("Data di atas bertipe = ", type(contoh_c_double))