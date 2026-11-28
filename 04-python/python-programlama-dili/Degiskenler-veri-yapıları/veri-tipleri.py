isim = "Mahmut"
yas = 26
kilo = 78.4
ogrenciMi = True

print(type(isim))
print(type(yas))
print(type(kilo))
print(type(ogrenciMi))

print("Ad: " + isim + "    Yaş: " + str(yas) + "   Kilo: " + str(kilo) + "   Öğrenci mi? " + str(ogrenciMi))



#   VERİ TİPİ DÖNÜŞÜMLERİ
# str()     int()   float()
sayi1 = input("1. sayıyı giriniz: ")
sayi2 = input("2. sayıyı giriniz: ")
top = sayi1 + sayi2
print(top)                 # input yazılanları str türünde alır işlem yapılmaz

sayi3 = int(input("1. sayıyı giriniz: "))
sayi4 = int(input("2. sayıyı giriniz: "))
top2 = sayi3 + sayi4
print(top2)                # int() yazarak hallederiz
