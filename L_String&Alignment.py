## LTIHAN STRING & ALGINMENT

# 1. Format Data Sederhana
print (5* "=", "SOAL 1", 5* "=")
nama = "Enami Asa"
umur = "19 tahun"
hobi = "Desain Grafis"
print (f"nama : {nama}, umur : {umur}, hobi : {hobi}")

# 2. Multiline dengan \n
print ("\n", 5* "=", "SOAL 2", 5* "=")
print (f"\n {3* "="} DATA SISIWA {3* "="}")
print (f"\nnama : {nama}, \numur : {umur}, \nhobi : {hobi}")

# 3. Multiline dengan \n
print ("\n", 5* "=", "SOAL 3", 5* "=")
print (f"""
======= PROFIL =======
nama : {nama}
umur : {umur}
hobi : {hobi}
======================
""")

# 4. Alignment dan Width
print ("\n", 5* "=", "SOAL 4", 5* "=")
nama_barang1 = "Mouse Wireless"
harga1       = 150000
stok1        = 12
nama_barang2 = "Keyboard Gaming"
harga2       = 300000
stok2        = 5
nama_barang3 = "Headset"
harga3       = 270000
stok3        = 20

print (f"""
Nama Barang     |      Harga |      Stok
{40*"-"}
{nama_barang1:15} | {harga1:>10,} | {stok1:>9}
{nama_barang2} | {harga2:>10,} | {stok2:>9}
{nama_barang3:15} | {harga3:>10,} | {stok3:>9}
{40*"-"}
""")

# 5. Alignment dan Width
print ("\n", 5* "=", "SOAL 5", 5* "=")
nama      = input("masukkan nama :")
umur      = int (input ("masukkan umur :"))
pekerjaan = input ("masukkan pekerjaan :")
tinggi    = int (input ("masukkan tinggi :"))
hobi      = input("masukkan hobi :")

print (f"""\n
{10*"="} BIODATA {10*"="}

Nama      : {nama}
Umur      : {umur} tahun
Pekerjaan : {pekerjaan}
Tinggi    : {tinggi} cm
Hobi      : {hobi}

{27* "="}
""")

# 6. Alignment dan Width
print ("\n", 5* "=", "SOAL 6", 5* "=")
nama_barang1 = input("masukkan nama barang :")
harga1       = int (input("masukkan harga:"))
stok1        = int (input("masukkan stok :"))
total1       = harga1 * stok1
nama_barang2 = input("masukkan nama barang :")
harga2       = int (input("masukkan harga:"))
stok2        = int (input("masukkan stok :"))
total2       = harga2 * stok2
nama_barang3 = input("masukkan nama barang :")
harga3       = int (input("masukkan harga:"))
stok3        = int (input("masukkan stok :"))
total3       = harga3 * stok3
total4       = total1 + total2 + total3

print (f"""\n
{10* "="} STRUK BELANJA {10* "="}
Barang       |       Harga |     Jumlah |   Total
--------------------------------------------------
{nama_barang1:13}|{harga1:>12} |{stok1:11} |{total1:9}
{nama_barang2:13}|{harga2:>12} |{stok2:11} |{total2:9}
{nama_barang3:13}|{harga3:>12} |{stok3:11} |{total3:9}
--------------------------------------------------
Total Bayar : {total4:>30}

""")