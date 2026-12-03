# ÖRNEK 1
ogrenciler = {
    101:{"ad":"Yiğit",
         "soyad":"Bilgi",
         "dogum":2010,
         "notlar": (40,80,90)},
    102:{"ad":"Ada",
         "soyad":"Bilgi",
         "dogum":2012,
         "notlar": (80,80,80)},
    103:{"ad":"Çınar",
         "soyad":"Turan",
         "dogum":2017,
         "notlar": (70,70,70)}}



# ÖRNEK 2
ogrenciNo = int(input("Öğrenci numarasını giriniz: "))
ogrenci = ogrenciler[ogrenciNo]
ortalama = (ogrenci["notlar"][0] + ogrenci["notlar"][1] + ogrenci["notlar"][2]) / 3

print(f" {ogrenciNo} numaralı {ogrenci['ad']} {ogrenci['soyad']} ismindeki öğrencinin yaşı {2026 - ogrenci['dogum']} ve not ortalaması {ortalama}")