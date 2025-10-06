a = float(input("Masukkan Angka : "))
b = float(input("Masukkan Angka : "))
c = float(input("Masukkan Angka : "))

if a >= b and a >= c :
    largest = a
elif b >= a and b >= c :
    largest = b
elif c >= b and c >= a :
    largest = c
else:
    print ("Tidak ada nilai terbesar")

print(f"Angka Terbesar Adalah : {largest}")