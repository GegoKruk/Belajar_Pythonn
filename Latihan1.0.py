import time
start_time = time.time()

print("Hello")
print("Indonesia")
print("halo kawan")

#ini adalah comment (tidak di eksekusi)
"""ini juga comment (tanda kutip 3) namanya 
comment multiline""" 
b = 10 #comment disini pun nga bakal dieksekusi
print(b)

a1 = 25000
a2 = 50000
print(a1)
print(a2)

nama = "Gega Ramadhan"
kata_2_nama = "Halo semuanya perkenalkan nama saya "
print(kata_2_nama + nama)

a = 50000
b = 45000
c = a - b
print(c)
for i in range(1,1000):
    a = 10
print(time.time() - start_time, "detik")
# kita bisa meng-compile python 
# ke yang namanya bytecode (lebih efisien) 
# lebih cepat daripada tidak di-compiles

#cara meng-compile (buka terminal)
#tuliskan py -m py_compile NamaFile.py