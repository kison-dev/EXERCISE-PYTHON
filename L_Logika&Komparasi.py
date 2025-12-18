## LATIHAN LOGIKA & KOMPARASI

# 1. Cek Rentang angka (< 5 atau > 15)
print (5* '=', "SOAL 1", 5* '=')
hasil = int (input("masukkan angka kurang dari 5\natau lebih dari 15 :"))
kurangdari = hasil < 5
print (f"hasil : {kurangdari}")
lebihdari = hasil > 15
print (f"hasil : {lebihdari}")
penggabungan = kurangdari or lebihdari
print (f"kesimpulan : {penggabungan}")

# 2. Cek angka di luar rentang 10–20
print ("\n", 5* '=', "SOAL 2", 5* '=')
hasil = int (input("masukkan angka kurang dari 10\natau lebih dari 20 :"))
kurangdari = hasil < 10
print (f"hasil : {kurangdari}")
lebihdari = hasil > 20
print (f"hasil : {lebihdari}")
penggabungan = kurangdari or lebihdari
print (f"kesimpulan : {penggabungan}")

# 3. Cek angka di tengah rentang (lebih dari 3 dan kurang dari 12)
print ("\n", 5* '=', "SOAL 3", 5* '=')
hasil = int (input("masukkan angka lebih dari 3\natau kurang dari 12 :"))
kurangdari = hasil < 12
print (f"hasil : {kurangdari}")
lebihdari = hasil > 3
print (f"hasil : {lebihdari}")
penggabungan = kurangdari and lebihdari
print (f"kesimpulan : {penggabungan}")

# 4. Gabungan tiga kondisi (0 < x < 5 atau 10 < x < 20)
print ("\n", 5* '=', "SOAL 4", 5* '=')
hasil = int (input("masukkan angka 1-20 :"))
lebihDari0 = hasil > 0
print (f"hasil : {lebihDari0}")
kurangDari5 = hasil < 5
print (f"hasil : {kurangDari5}")
lebihDari10 = hasil > 10 
print (f"hasil : {lebihDari10}")
kurangDari20 = hasil < 20 
print (f"hasil : {kurangDari20}")
penggabungan = lebihDari0 and kurangDari5 or lebihDari10 and kurangDari20
print (f"kesimpulan : {penggabungan}")

# 5. Cek bilangan aman (bukan 7, bukan 13)
print ("\n", 5* '=', "SOAL 5", 5* '=')
hasil = int (input("masukkan angka 1-20 :"))
bukan7 = hasil != 7
print (f"hasil : {bukan7}")
bukan13 = hasil != 13
print (f"hasil : {bukan13}")
penggabungan = bukan7 and bukan13
print (f"kesimpulan : {penggabungan}")

# 6. Gabungan logika 4 batas (seperti yang kamu buat)
print ("\n", 5* '=', "SOAL 6", 5* '=')
hasil = int (input("masukkan angka 1-30 :"))
lebihDari2 = hasil > 2
print (f"hasil : {lebihDari2}")
kurangDari8 = hasil < 8
print (f"hasil : {kurangDari8}")
lebihDari15 = hasil > 15 
print (f"hasil : {lebihDari15}")
kurangDari30 = hasil < 30 
print (f"hasil : {kurangDari30}")
penggabungan = lebihDari2 and kurangDari8 or lebihDari15 and kurangDari30
print (f"kesimpulan : {penggabungan}")

# 7. Logika campuran dengan tanda negatif
print ("\n", 5* '=', "SOAL 7", 5* '=')
hasil = int (input("masukkan angka -10-100 :"))
kurangDari0 = hasil < 0
print (f"hasil : {kurangDari0}")
lebihDari50 = hasil > 50
print (f"hasil : {lebihDari50}")
kurangDari10 = hasil <= -10 
print (f"hasil : {kurangDari10}")
lebihDari100 = hasil >= 100 
print (f"hasil : {lebihDari100}")
penggabungan = kurangDari0 and kurangDari10 or lebihDari50 and lebihDari100
print (f"kesimpulan : {penggabungan}")

# 8. Kondisi 4 bagian seperti (0+++5-----8+++11)
print ("\n", 5* '=', "SOAL 8", 5* '=')
hasil = int (input("masukkan angka 1-20 :"))
lebihDari0 = hasil > 0
print (f"hasil : {lebihDari0}")
kurangDari5 = hasil < 5
print (f"hasil : {kurangDari5}")
lebihDari8 = hasil > 8 
print (f"hasil : {lebihDari8}")
kurangDari11 = hasil < 11 
print (f"hasil : {kurangDari11}")
penggabungan = lebihDari0 and kurangDari5 or lebihDari8 and kurangDari11
print (f"kesimpulan : {penggabungan}")

# 9. Cek bilangan dalam zona “aman” (5–9 atau 20–25)
print ("\n", 5* '=', "SOAL 9", 5* '=')
hasil = int (input("masukkan angka 1-25 :"))
lebihDari5 = hasil > 5
print (f"hasil : {lebihDari5}")
kurangDari9 = hasil <= 9
print (f"hasil : {kurangDari9}")
lebihDari20 = hasil >= 20
print (f"hasil : {kurangDari10}")
kurangDari25 = hasil <= 25 
print (f"hasil : {kurangDari25}")
penggabungan = lebihDari5 and kurangDari9 or lebihDari20 and kurangDari25
print (f"kesimpulan : {penggabungan}")

# 10. Gabungan besar (Range kompleks)
print ("\n", 5* '=', "SOAL 10", 5* '=')
hasil = int (input("masukkan angka 1-20 :"))
kurangDari3 = hasil < 3
print (f"hasil : {kurangDari3}")
lebihDari6 = hasil > 6
print (f"hasil : {lebihDari50}")
kurangDari12 = hasil < 12 
print (f"hasil : {kurangDari12}")
lebihDari18 = hasil > 18
print (f"hasil : {lebihDari18}")
penggabungan = kurangDari3 and lebihDari6 or kurangDari12 and lebihDari18
print (f"kesimpulan : {penggabungan}")