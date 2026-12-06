# ÖRNEK 1
markalar = ["Toyota","BMW","Renault","Mercedes"]

# ÖRNEK 2
print("Liste " + str(len(markalar)) + " elemanlıdır.")

# ÖRNEK 3
ilkE = markalar[0]
sonE = markalar[-1]
print(f"Listenin ilk elemanı {ilkE}. Son elemanı {sonE}'dir.")

# ÖRNEK 4
markalar[2] = "Togg"
print(markalar)

# ÖRNEK 5
print("Togg" in markalar)

# ÖRNEK 6
del markalar[0:2]
print(markalar)

# ÖRNEK 7
markalar = markalar + ["Ford","Citroen"]
print(markalar)

# ÖRNEK 8
del markalar[-1]
print(markalar)

# ÖRNEK 9
ogrenci1 = ["Yiğit Bilgi",2010,[70,80,90]]
ogrenci2 = ["Ada Bilgi",2011,[70,70,80]]
ogrenci3 = ["Çınar Turan",2017,[60,60,90]]
print("")

# ÖRNEK 10
yas1 = 2026 - ogrenci1[1]
yas2 = 2026 - ogrenci2[1]
yas3 = 2026 - ogrenci3[1]
print(f"{ogrenci1[0]} {yas1} yaşında.")
print(f"{ogrenci2[0]} {yas2} yaşında.")
print(f"{ogrenci3[0]} {yas3} yaşında.")

# ÖRNEK 11
not1 = (ogrenci1[2][0] + ogrenci1[2][1] + ogrenci1[2][2]) / 3
not2 = (ogrenci2[2][0] + ogrenci2[2][1] + ogrenci2[2][2]) / 3
not3 = (ogrenci3[2][0] + ogrenci3[2][1] + ogrenci3[2][2]) / 3
print(f"{ogrenci1[0]}'nin not ortalaması {not1}")
print(f"{ogrenci2[0]}'nin not ortalaması {round(not2,2)}")
print(f"{ogrenci3[0]}'ın not ortalaması {not3}")

