#Fibbonacci

n = int(input("Masukkan nilai n untuk deret fibbonacci : "))

a, b = 0, 1

print (f"Deret fibbonacci hingga {n} : ")

while a <= n :
    print(a, end=" ")
    a, b = b, a+b