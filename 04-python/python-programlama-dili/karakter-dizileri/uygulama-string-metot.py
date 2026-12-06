kursAdi = "Btk Akademi Python ile Programlama Dersleri"
website = "https://www.btkakademi.gov.tr/"

# ÖRNEK 1
sonuc1 = ' Btk Akademi '.strip()
print(sonuc1)   # Btk Akademi

# ÖRNEK 2
sonuc2 = kursAdi.lower()
print(sonuc2)   # btk akademi python ile programlama dersleri

# ÖRNEK 3
sonuc3 = website.count(".")
print(sonuc3)   # 3

# ÖRNEK 4
sonuc4 = website.startswith("https")
print(sonuc4)   # True

# ÖRNEK 5
sonuc5 = website.endswith("tr")
print(sonuc5)   # False

# ÖRNEK 6
sonuc6 = kursAdi.isalpha()
print(sonuc6)

# ÖRNEK 7
sonuc7 = kursAdi.replace(" ", "-")
print(sonuc7)

# ÖRNEK 8
sonuc8 = kursAdi.replace("Python", "ReactJs")
print(sonuc8)

# ÖRNEK 9
sonuc9 = website.find("www")
if sonuc9 >= 0:
    print(True)
else:
    print(False)

# ÖRNEK 10
sonuc10 = kursAdi.split()
print(sonuc10)

# BİTTİE


