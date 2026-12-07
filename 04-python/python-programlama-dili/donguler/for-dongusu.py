# for => list


sayilar = [1,2,3,4,5,6,7,8,9]

for x in sayilar:
    print(x)            # tüm liste elemanlarını yazdırır

for x in sayilar:
    print("Merhaba")    # eleman sayısı kadar "Merhaba" yazar

# strings

adsoyad = "Cengiz Pakel"

for a in adsoyad:
    print(a)      # yine tüm elemanları sırayla verir (" " dahil)

#tuples

tuple1 = [(1,2),(3,4),(5,6)]

for (a,b) in tuple1:
    print(a,b)    # böyle iç içe olanlarıda verebiliriz

#dicts

dict1 = {"Yozgat":"66","Ankara":"06","Kırıkkale":"71"}

for c in dict1:
    print(c)           # bununla keylere ulaşırız
    print(dict1[c])    # bununla value bilgileri gelir

# YA DA

for c in dict1.keys():
    print(c)
for c in dict1.values():
    print(c)

# VEYAHUT HEPSİ

for c,e in dict1.items():
    print(c,e)