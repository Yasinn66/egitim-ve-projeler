
# ENUMERATE
markalar = ["bmw","volvo","audi","tofaş"]

ornek = enumerate(markalar) # değerleri numaralandırır
print(type(ornek))
print(list(ornek))

for sira,marka in enumerate(markalar,1):
    print(f"{sira}-{marka}")


# ZİP
numara = [100,200,300]
ogrenci = ["ayşe","ali","canan"]

print(list(zip(numara,ogrenci)))

for no,isim in zip(numara,ogrenci):
    print(no,isim)