## LATIHAN INPUT DATA

# 1. Buat program yang meminta input string, lalu tampilkan isi dan tipe datanya.
print (5* '=', "SOAL 1", 5* '=')
input_str = input ('masukkan input :')
print (input_str, 'type :', type (input_str))

# 2. Buat program yang meminta input angka lalu ubah menjadi tipe integer dan tampilkan tipe datanya.
print ("\n", 5* '=', "SOAL 2", 5* '=')
input_int = int (input ('masukkan input :'))
print (input_int, 'type :', type (input_int))

# 3. Buat program yang meminta input angka desimal, ubah menjadi float, lalu tampilkan hasil dan tipenya.
print ("\n", 5* '=', "SOAL 3", 5* '=')
input_float = float (input ('masukkan input :'))
print (input_float, 'type :', type (input_float))
       
# 4. Buat program yang menerima input "True" atau "False" dan ubah menjadi boolean.
print ("\n", 5* '=', "SOAL 4", 5* '=')
teks      = input ('masukkan true / false :')
data_bool = teks.lower () == "true"
print ('nilai :', data_bool , "type :", type (data_bool))

# 5. Buat program yang menerima input angka dan ubah menjadi complex.
print ("\n", 5* '=', "SOAL 5", 5* '=')
input_complex = complex (input ('masukkan input :'))
print (input_complex, 'type :', type (input_complex))

# 6. Buat program yang meminta input angka (float), lalu konversikan ke c_double menggunakan ctypes.
print ("\n", 5* '=', "SOAL 6", 5* '=')
from ctypes import c_double
input_c_double = c_double (int (input ('masukkan input :')))
print (input_c_double, 'type :', type (input_c_double))

# 7. Buat program yang menerima input angka (string), lalu tampilkan
print ("\n", 5* '=', "SOAL 7", 5* '=')
input_str = input ('masukkan input :')
print (input_str, 'type sebelum :', type (input_str))

input_str = int (input_str)
print (input_str, 'type sesudah :', type (input_str))

# 8. Buat program yang menerima input angka (string), lalu ubah menjadi float dan tampilkan tipenya.
print ("\n", 5* '=', "SOAL 8", 5* '=')
input_float = input ('masukkan input :')
print (input_float, 'type sebelum :', type (input_float))

input_float =float (input_float)
print (input_float, 'type sesudah :', type (input_float))

# 9. Buat program yang menerima input angka integer, lalu ubah menjadi string dan tampilkan hasilnya serta tipe datanya.
print ("\n", 5* '=', "SOAL 9", 5* '=')
input_int = int (input ('masukkan '))
print (input_int, 'type :', type (input_int))
input_str = str (input_int)
print (input_str, 'type :', type (input_str))

# 10. Buat program yang menerima input "1" atau "0" lalu konversikan ke boolean
print ("\n", 5* '=', "SOAL 10", 5* '=')
input_bool = bool (int (input ('masukkan input:')))
print (input_bool, 'type :', type (input_bool))

# 11. Buat program yang menerima input angka kompleks dalam format "10j" atau "5+2j", lalu ubah ke tipe complex dan tampilkan tipenya
print ("\n", 5* '=', "SOAL 11", 5* '=')
input_c_double = complex (input ('masukkan input :'))
print (input_c_double, 'type :', type (input_c_double))

# 12. Buat program yang menerima input nama (string), umur (di-casting menjadi int), dan tinggi (di-casting menjadi float).
print ("\n", 5* '=',"SOAL 12", 5* '=')
input_nama   = input ('masukkan nama :')
print ("type :", type (input_nama))
input_umur   = int (input ('masukkan umur :'))
print ("type :", type (input_umur))
input_tinggi = float (input ('masukkan tinggi :'))
print ("type :", type (input_tinggi))

# 13. Buat program yang meminta input tahun lahir (string → int), lalu hitung umur pada tahun 2025 dan tampilkan hasilnya.
print ("\n", 5* '=', "SOAL 13", 5* '=')
input_lahir = int (input ('masukkan tahun lahir :'))
print ('umur anda tahun 2025 :', 2025 - input_lahir)

# 14. Buat program yang meminta input angka (string)
print ("\n", 5* '=', "SOAL 14", 5* '=')
input_str      = input ('masukkan input :')
print (input_str, 'type :', type (input_str))
input_int      = int (input_str)
print (input_int, 'type :', type (input_str))
from ctypes import c_double
input_c_double = c_double (float (input_str))
print (input_c_double, 'type :', type (input_c_double))