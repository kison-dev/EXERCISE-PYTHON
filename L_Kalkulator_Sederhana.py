## LATIHAN KALKULATOR SEDERHANA

print (10* "=", "KALKULATOR SEDERHANA", 10* "=", "\n" )

angka_1 = float(input("masukkan angka :"))
operator = input ("masukkan operator (+,-,x,/):")
angka_2 = float(input("masukkan angka :"))

if operator == '+' :
    hasil = angka_1 + angka_2
    print ("hasilnya :", hasil)
elif operator == "-" :
    hasil = angka_1 - angka_2
    print ("hasilnya :", hasil)
elif operator == "x" or operator == "*":
    hasil = angka_1 * angka_2
    print ("hasilnya :", hasil)
elif operator == '/' :
    hasil = angka_1 / angka_2
    print ("hasilnya :", hasil)
else :
    print ("mikir sendiri")