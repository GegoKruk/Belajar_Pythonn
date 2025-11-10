#Latihan Operator Bitwise, Operasi Biner, Binary
#Bitewise = Operasi Masing-masing bit
#Operasi Bitwise OR (|), AND (&), XOR (^), NOT (~)
a = 5
b = 3

#1. Bitwise OR (|)
c = a | b
print('\n==========OR(|)==========')
print('Nilai =',a,', Binary =', format(a,'08b'))
print('Nilai =',b,', Binary =', format(b,'08b'))

print('--------------------------------(|)')
print('Nilai =',c,', Binary =', format(c,'08b'))


#2. Bitwise AND (&)
c = a & b
print('\n==========AND(&)==========')
print('Nilai =',a,', Binary =', format(a,'08b'))
print('Nilai =',b,', Binary =', format(b,'08b'))

print('--------------------------------(&)')
print('Nilai =',c,', Binary =', format(c,'08b'))


#3. Bitwise XOR (^)
c = a ^ b
print('\n==========XOR(^)==========')
print('Nilai =',a,', Binary =', format(a,'08b'))
print('Nilai =',b,', Binary =', format(b,'08b'))

print('--------------------------------(^)')
print('Nilai =',c,', Binary =', format(c,'08b'))


#4. Bitwise NOT (~)
c = ~a 
print('\n==========NOT(~)==========')
print('Nilai =',a,'  , Binary =', format(a,'08b'))
print('--------------------------------(~)')
print('Nilai =',c,' , Binary =', format(c,'08b'))

# Operasi Not akan kebalikannya, sehingga minus (-)
# (tapi mirrornya tidak on point, tetapi geser kekiri satu digit)
# -5 -4 -3 -2 -1 (disini mirrornya) 0 1 2 3 4 5
# karena 0 tidak punya negatif
# ketika a di not-kan (~a) yang dimana nilai a adalah 5,
# maka hasil not akan geser ke kiri satu digit yaitu menjadi -6 

#jika ingin tetap positif, bisa dibalik dengan XOR
print('--------------------------------(^)')
d = 0b00000101
e = 0b11111111
print('Nilai =', e^d,', Biner  =', format(e^d, '08b'))


#5. Right Shift (>>)
c = a #contoh yg belum di R.Shift
d = a >> 1 #bilangan mengatakan berapa kali digeser
print('\n==========R.Shift(>>)==========')
print('Nilai =',c,' , Binary =', format(c,'08b'), '(Belum di Right Shift)')
print('Nilai =',d,' , Binary =', format(d,'08b'), '(Sudah di Right Shift)')

#6. Left Shift (<<)
c = a #contoh yg belum di L.Shift
d = a << 1 #bilangan mengatakan berapa kali digeser
print('\n==========L.Shift()==========')
print('Nilai =',c,' , Binary =', format(c,'08b'), '(Belum di Left Shift)')
print('Nilai =',d,', Binary =', format(d,'08b'), '(Sudah di Left Shift)')