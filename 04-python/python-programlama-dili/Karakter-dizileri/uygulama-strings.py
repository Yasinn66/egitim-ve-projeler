title = "Python ile Programlama Dersleri"

# ÖRNEK 1
degiskenSayisi = len(title)
print("Değişken içindeki karakteri sayısı: " + str(degiskenSayisi))

# ÖRNEK 2
print(title[:7])    #Python

# ÖRNEK 3
print("İlk 5 karakter: " + title[:5] + "    " + "Son 5 karakter: " + title[-5:])

# ÖRNEK 4
print(title[::-1])  #irelsreD amalmargorP eli nohtyP

# ÖRNEK 5
isim = input("Öğrenci ismini giriniz: ")
not1 = input("Öğrencinin 1. notunu giriniz: ")
not2 = input("Öğrencinin 2. notunu giriniz: ")
ort = (float(not1) + float(not2)) / 2

print(f"{isim} isimli öğrencinin 1. notu {not1}, 2. notu {not2} ve not ortalaması {ort} olarak hesaplanmıştır.")
