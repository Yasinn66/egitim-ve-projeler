# ÖRNEK 1
veliIzni = True
yas = 16
print((yas > 18) or (veliIzni == True))

# ÖRNEK 2
dersNot = int(input("Ders notunuzu giriniz: "))
if dersNot < 100 and dersNot > 50:
    print("Geçtin")
else:
    print("Kaldın")

# ÖRNEK 3
notOrt = 66
zayif = False
if notOrt >= 70 and not(zayif):
    print("Teşekkür alabilirsin.")
else:
    print("Teşekkür yok.")

# ÖRNEK 4
lisans = True
onLisans = False
print(lisans or onLisans)

# ÖRNEK 5
username = "ads"
email = "ads.com"
parola = "1234"
bilgi = input("username ya da email giriniz: ")
girParola = input("parola giriniz: ")

sonuc = (bilgi == username or bilgi == email) and (parola == girParola)
print(sonuc)