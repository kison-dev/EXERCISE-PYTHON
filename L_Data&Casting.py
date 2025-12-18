## LATIHAN DATA

# 1. Tipe Data Integer
print (5* '=', "SOAL 1", 5* '=')
umur  = 19
print ("umur :", umur)
print ("type :", type (umur))

# 2. Tipe Data Float
print (5* '=', "SOAL 2", 5* '=')
tinggi = 169.5
print ("tinggi :", tinggi, "cm")
print ("type :", type (tinggi))

# 3. Tipe Data String
print (5* '=', "SOAL 3", 5* '=')
nama = "Daffa"
print ("nama :", nama, "keren")
print ("type :", type (nama))

# 4. Tipe Data Boolean
print (5* '=', "SOAL 4", 5* '=')
is_student = True
print ("nilai :", is_student,)
print ("type :", type (is_student))

# 5. Konversi (Casting) Integer → Float
print (5* '=', "SOAL 5", 5* '=')
angka = 10 
angka = float (angka)
print ("nilai :", angka,)
print ("type :", type (angka))

# 6. Konversi Float → Integer
print (5* '=', "SOAL 6", 5* '=')
berat = 55.7
print ("sebelum :", berat)
berat = int (berat)
print ("sesudah :", berat)

# 7.Konversi String → Integert
print (5* '=', "SOAL 7", 5* '=')
angka = str (input ("masukkan angka :"))
print ("type sebelum :", type (angka))
angka = int (angka)
print ("type sesudah :", type (angka))

# 8.String → Float
print (5* '=', "SOAL 8", 5* '=')
nilai = str (input ("masukkan nilai :"))
print ("nilai :", nilai,)
print ("type :", type (nilai))

# 9.Integer → String
print (5* '=', "SOAL 9", 5* '=')
nilai = 90
nilai = str (nilai)
print ("nilai :", nilai, "type :", type (nilai))

# 10.Integer → String
print (5* '=', "SOAL 10", 5* '=')
login = True
login = int (login)
print ("nilai :", login)

# 11.Integer → String
print (5* '=', "SOAL 11", 5* '=')
x = "250"
print ("type :", type (x))

# 12.Campuran String + Casting
print (5* '=', "SOAL 12", 5* '=')
nama   = input ("nama :")
print ("type :", type (nama))
umur   = int (input ("umur :"))
print ("type :", type (umur))
tinggi = float (input ("tinggi :"))
print ("type :", type (tinggi))

# 13.Operasi Dengan Casting
print (5* '=', "SOAL 13", 5* '=')
tahun_lahir = int (input ("masukkan tahun lahir :"))
print ("umur anda :", 2025 - tahun_lahir)

# 14.Operasi Dengan Casting
print (5* '=', "SOAL 15", 5* '=')
a = "10"
b = 5
c = int (a) + b
print ("nilai c :", c, "type :", type (c))

# 15.Membuat kasir sederhana
print (5* '=', "SOAL 15", 5* '=')
harga_barang  = int (input ("masukkan harga barang :"))
jumlah_barang = int (input ("masukkan jumlah barang :"))
total_harga   = int (harga_barang * jumlah_barang)
print ("total harga :", total_harga)
