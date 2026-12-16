def faktoriyel(x):
    x = int(x)

    if x < 0:
        raise ValueError("negatif değer")

    sonuc = 1
    for i in range(1,x+1):
        sonuc *= i

    return sonuc

for i in [3,9,"12as",4,2,"4r","1",-2]:
    try:
        x = faktoriyel(i)
        print(x)
    except ValueError as e:
        print(e)
        continue


# ÖRNEK 2

def ParolaKontrol(parola):
    turkKarakters = ["ş","ı","ü","ğ","ö","ç"]

    for i in parola:
        if i in turkKarakters:
            raise ValueError("hatalı karakter")
        
    print("no problem, you are login")

parola = input("parola: ")

try:
    ParolaKontrol(parola)
except Exception as e:
    print(e)