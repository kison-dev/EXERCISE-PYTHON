## LATIHAN OPERASI LOGIKA

# 1. Buat variabel a = False, kemudian buat variabel b yang berisi hasil not a. Cetak hasilnya.
print (5* '=', "SOAL 1", 5* '=')
a = False
b = not a
print ("hasil :", b)

# 2. Buat variabel x = True, lalu cetak hasil not x.
print ("\n", 5* '=', "SOAL 2", 5* '=')
x = True 
print ("hasil :", not x)

# 3. Buat program yang meminta input boolean dari user (True/False), lalu tampilkan hasil not input.
print ("\n", 5* '=', "SOAL 3", 5* '=')
teks      = input("masukkan True/False :")
data_bool = teks.lower () == "true"
print ("hasil :", not data_bool)

# 4. Tentukan hasil dari ekspresi berikut
print ("\n", 5* '=', "SOAL 4", 5* '=')
print ("hasil :", not True)
print ("hasil :", not False)

# 5. Buat variabel a = False, b = True, lalu tampilkan hasil a or b.
print ("\n", 5* '=',"SOAL 5", 5* '=')
a = False 
b = True
print ("hasil :", b or a)

# 6. Minta user memasukkan dua nilai boolean, lalu tampilkan hasil a or b.
print ("\n", 5* '=', "SOAL 6", 5* '=')
a = input ("masukkan nilai a (true/false) :")
b = input ("masukkan nilai b (true/false) :")
a = a.lower () == "true"
b = b.lower () == "false"
print ("hasil a or b :", a or b)

# 7. Tentukan hasil operasi berikut
print ("\n", 5* '=', "SOAL 7", 5* '=')
print ("hasil 1 :", False or True)
print ("hasil 2 :", False or False)

# 8. Buat program yang mengecek
print ("\n", 5* '=',"SOAL 8", 5* '=')
a = int (input ("masukkan nilai > 5 / <2 :"))
a = (a > 5)
b = (a < 2)
print ("hasil :", a or b)

# 9. Buat variabel a = True, b = True, tampilkan hasil a and b.
print ("\n", 5* '=', "SOAL 9", 5* '=')
a = True
b = True
print ("hasil :", a or b)

# 10. Tentukan hasil dari operasi berikut
print ("\n", 5* '=', "SOAL 10", 5* '=')
print ("hasil 1 :", True and False)
print ("hasil 2 :", False and False)

# 11. Buat program yang meminta dua angka, dan memberikan output True jika keduanya lebih besar dari 10 (menggunakan AND).
print ("\n", 5* '=', "SOAL 11", 5* '=')
a = int (input("masukkan nilai > 10 :"))
a = (a > 10)
b = int (input ("masukkan nilai > 10 :"))
b = (a > 10)
print ("hasil :", a and b)

# 12. Tentukan hasil dari operasi berikut (gunakan operator != sebagai XOR)
print ("\n", 5* '=', "SOAL 12", 5* '=')
print ("hasil 1 :", True != False)
print ("hasil 1 :", True != True)

# 13. Buat variabel x = False, y = True, lalu tampilkan hasil x != y.
print ("\n", 5* '=', "SOAL 13", 5* '=')
x = False
y = True
print ("hasil :", x != y)

# 14. Buat program yang meminta input dua nilai boolean dari user, lalu tampilkan hasil XOR
print ("\n", 5* '=', "SOAL 14", 5* '=')
nilai_bool = input ("masukkan nilai (true / false) :")
a          = nilai_bool.lower () == "true"
nilai_bool = input ("masukkan nilai (true / false) :")
b          = nilai_bool.lower () == "false"
print ("hasil :", a != b)