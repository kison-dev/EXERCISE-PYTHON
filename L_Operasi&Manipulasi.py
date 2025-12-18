## LATIHAN OPERASI DAN MANIPULASI

# 1. Concatenate String
print (5* "=", "SOAL 1", 5* "=")
nama_depan = "andi"
nama_belakang = "wijaya"
gabungan = nama_depan + " " + nama_belakang
print (gabungan)

# 2. Panjang String
print ("\n", 5* "=", "SOAL 2", 5* "=")
print ("panjang andi wijaya :",len(gabungan))

# 3. Panjang String
print ("\n", 5* "=", "SOAL 3", 5* "=")
kata = "belajar python"
hurufP = "p" in kata
hurufZ = "z" not in kata
print (f"{kata} \napakah kata p ada di kalimat : {hurufP} \napakah huruf z tidak ada di kalimat : {hurufZ}")

# 4. Mengulang String
print ("\n", 5* "=", "SOAL 4", 5* "=")
print (f"{10* "="}\n{10* "-"}")

# 5. Indexing String
print ("\n", 5* "=", "SOAL 5", 5* "=")
teks = "programming"
print (f"karakter indeks ke-0 : {teks [0]}")
print (f"karakter indeks ke-1 : {teks [1]}")
print (f"karakter indeks ke-0 : {teks [3:7]}")
print (f"karakter indeks ke-0 : {teks [0::2]}")

# 6. Karakter Paling Kecil & Besar
print ("\n", 5* "=", "SOAL 6", 5* "=")
kata = "python"
besar = max(kata)
kecil = min(kata)
print (f"paling kecil : {kecil}\npaling besar : {besar}")

# 7. Method .count()
print ("\n", 5* "=", "SOAL 7", 5* "=")
kalimat = "saya sedang belajar python"
count = kalimat.count("a")
print (f"jumlah huruf a : {str(count)}")

# 8. Upper & Lower
print ("\n", 5* "=", "SOAL 8", 5* "=")
salam = "Halo Dunia"
upper = salam.upper()
print (upper)
lower = salam.lower()
print (lower)

# 9. Method islower() & isupper()
print ("\n", 5* "=", "SOAL 9", 5* "=")
kata1 = "python"
kata2 = "PYTHON"
upper = kata2.isupper()
print (f"apakah Upper : {upper}")
lower = kata1.islower()
print (f"apakah Lower : {lower}")

# 10. isalpha() & isalnum()
print ("\n", 5* "=", "SOAL 10", 5* "=")
a = "belajar"
b = "belajar123"
print (f'a adalah : {a.isalpha()}\nb adalah : {b.isalnum()}')