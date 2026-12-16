# ÖRNEK 1

liste = ["1","3","5","20b","abc","10a","60"]
for i in liste:
    try:
        sonuc = int(i)
        print(i)
    except ValueError:
        continue


# ÖRNEK 2

while True:
    sayi = input("sayı giriniz (çıkış:q): ")
    if sayi == "q":
        break

    try:
        sonuc = float(sayi)
        print(f"Doğru {sonuc} bir sayıdır.")
    except Exception as x:
        print(f"Yanlış {sonuc} bir sayı değildir. ({x})")
        continue


# ÖRNEK 3

urun = {"urunAdi":"bmw"}

def get(liste,key):
    try:
        return liste[key]
    except:
        return None

print(get(urun,"fiyat"))
print(get(urun,"urunAdi"))
        