#Print bilangan ganjil

n = int(input("Masukkan nilai n untuk mencetak bilngan ganjil : "))

print (f"Bilangan ganjil hingga {n} : ")

for i in range(1,n+1,2) :
    print(f"{i}", end =" ")