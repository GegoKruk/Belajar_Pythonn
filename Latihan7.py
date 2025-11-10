#Latihan Perhitungan Sederhana
#Konversi satuan temperatur

#CELCIUS 
print("===CELCIUS===")
celcius = float(input("Masukkan nilai dalam celcius = "))
print("Suhu dalam Celcius adalah = ", celcius, "C")
#Konversi ke Reamur
c_reamur = (4/5) * celcius
print("Suhu dalam Reamur adalah = ", c_reamur, "R")
#Konversi ke Fahrenheit
c_fahrenheit = (9/5) * celcius + 32
print("Suhu dalam Fahrenheit adalah = ", c_fahrenheit, "F")
#Konversi ke Kelvin
c_kelvin = celcius + 273.15
print("Suhu dalam Kelvin adalah = ", c_kelvin, "K")


#REAMUR
print("===REAMUR===")
reamur = float(input("Masukkan nilai dalam Reamur = "))
print("Suhu dalam Reamur adalah = ", reamur, "R")
#Konversi ke Reamur
r_celcius = (5/4) * reamur
print("Suhu dalam Celcius adalah = ", r_celcius, "C")
#Konversi ke Fahrenheit
r_fahrenheit = (9/4) * reamur + 32
print("Suhu dalam Fahrenheit adalah = ", r_fahrenheit, "F")
#Konversi ke Kelvin
r_kelvin = (5/4) * reamur + 273.15
print("Suhu dalam Kelvin adalah = ", r_kelvin, "K")


#FAHRENHEIT
print("===Fahrenheit===")
fahrenheit = float(input("Masukkan nilai dalam Fahrenheit = "))
print("Suhu dalam Fahrenheit adalah = ", fahrenheit, "F")
#Konversi ke Reamur
f_celcius = (5/9) * (fahrenheit - 32)
print("Suhu dalam Celcius adalah = ", f_celcius, "C")
#Konversi ke Fahrenheit
f_reamur = (4/9) * (fahrenheit - 32) 
print("Suhu dalam Reamur adalah = ", f_reamur, "F")
#Konversi ke Kelvin
f_kelvin = (5/9) * (fahrenheit - 32) + 273.15
print("Suhu dalam Kelvin adalah = ", f_kelvin, "K")


#KELVIN
print("===Kelvin===")
kelvin = float(input("Masukkan nilai dalam Kelvin = "))
print("Suhu dalam Kelvin adalah = ", kelvin, "K")
#Konversi ke Reamur
k_celcius = kelvin - 273.15
print("Suhu dalam Celcius adalah = ", f_celcius, "C")
#Konversi ke Fahrenheit
k_reamur = (4/5) * (kelvin - 273.15)
print("Suhu dalam Reamur adalah = ", f_reamur, "R")
#Konversi ke Kelvin
k_fahrenheit = (9/5) * (kelvin - 273.15) + 32 
print("Suhu dalam Fahrenheit adalah = ", k_fahrenheit, "F")