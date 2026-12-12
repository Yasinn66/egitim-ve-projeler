def selamlama(isim,mesaj="Naber"):
    return f"{mesaj} {isim}"

sonuc = selamlama("Ali","Merhaba")
print(sonuc)
# Normalde 2 değer girerek böyle fonk çalıştırırız

sonuc = selamlama("Ali")
print(sonuc)
# Ama default olarak (mesaj = naber) dediğimiz için boş bırakınca default değeri verir



def araba(renk = "kırmızı", marka = "bmw"):
    return f"{renk} {marka}"
sonuc2 = araba()
print(sonuc2)   # böylede olur



def toplama(a,b):
    return a+b
def cikarma(a,b):
    return a-b
def islem(a,b,fn):
    return fn(a,b)

sonuc3 = islem(20,10,toplama)
print(sonuc3)

