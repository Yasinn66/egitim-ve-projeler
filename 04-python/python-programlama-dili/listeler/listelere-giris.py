kurum = "Btk Akademi".split()   #str den list'e

print(type(kurum))
print(kurum)
print(kurum[0])
print(kurum[0] + kurum[1])

sayilar = [1,2,3,4,5]

print(type(sayilar))
print(type(sayilar[-1]))

isimler = ["ali","ayşe","mahmut"]

print(type(isimler))
print(type(isimler[2]))

harfler = [["a","b"],["x","y"]]

print(harfler)
print(harfler[1])
print(harfler[1][0])


#   LİSTE TANIMLAMA
diller = ["eng","tur","ita","spa"]

print(diller[0:2])  #vb herşey yine geçerli

#   Güncelleme
diller[2] = "deu"
print(diller)

diller = diller + ["rus","jpn"]
print(diller)

sonuc1 = "tur" in diller
sonuc2 = "ara" in diller    # koşul ifadeleri
print(sonuc1)
print(sonuc2)

for dil in diller:
    print(dil)      # for döngüsü ile değişkenin içeriğini verir

del diller[-1]
print(diller)       # del ile istediğimiz herhangi elemanı silebiliriz
