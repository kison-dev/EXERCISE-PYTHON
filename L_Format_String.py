## LATIHAN FORMAT STRING

# 1. Format generic
print (5* '=', "SOAL 1", 5* '=')
nama = "Daffa"
umur = 19
print (f"nama saya {nama} dan umur saya {umur} tahun")

# 2. Format boolean
print ("\n", 5* '=', "SOAL 2", 5* '=')
is_online = False
print (f"status online : {is_online}")

# 3. Format angka desimal
print ("\n", 5* '=', "SOAL 3", 5* '=')
nilai = 89.75621
print (f"nilai : {nilai:.2f}")

# 4. Format bilangan bulat
print ("\n", 5* '=', "SOAL 4", 5* '=')
jumlah = 2500
print (f"jumlah : {nilai:,}")

# 5. Leading zero
print ("\n", 5* '=', "SOAL 5", 5* '=')
no_nota = 375
print (f"jumlah : {no_nota:06}")

# 6. Format persen
print ("\n", 5* '=', "SOAL 6", 5* '=')
diskon = 0.125
print (f"diskon : {diskon:.1%}")

# 7. Menampilkan tanda + / -
print ("\n", 5* '=', "SOAL 7", 5* '=')
profit = 150
loss = -85
print (f"""profit : {profit:+d}
loss : {loss:-d}
""")

# 8. Operasi aritmatika di dalam f-string
print ("\n", 5* '=', "SOAL 8", 5* '=')
harga = 12000
jumlah = 3
print (f"total : {harga * jumlah}")

# 9. Operasi aritmatika di dalam f-string
print ("\n", 5* '=', "SOAL 9", 5* '=')
angka = 45
print (f"binary : {bin(angka)}")
print (f"oct : {oct(angka)}")
print (f"hex : {hex(angka)}")

# 10. Operasi aritmatika di dalam f-string
print ("\n", 5* '=', "SOAL 10", 5* '=')
nama = "Rafi"
nilai = 92.736
lulus = True
print (f"nama : {nama} | nilai {nilai:.2f} | lulus : {lulus}")