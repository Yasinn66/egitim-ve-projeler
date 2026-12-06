
benzinFiyat = 39.35
dizelFiyat = 41.71
lpgFiyat = 20.28

toplamYakitUcreti = 0
ortalamaTuketim = float(input("Aracın 100 km'deki yakıt tüketim miktarı (litre): "))
alinanYol = float(input("Gidilen mesafe (km): "))
yakitTipi = input("Aracın yakıt tipini giriniz (benzin,dizel,lpg):")

toplamYakitTuketimi = alinanYol * (ortalamaTuketim / 100)

if yakitTipi == "benzin":
    toplamYakitUcreti = benzinFiyat * toplamYakitTuketimi
    print(f"Ödenecek tutar {toplamYakitUcreti} tl'dir.")
elif yakitTipi == "dizel":
    toplamYakitUcreti = dizelFiyat * toplamYakitTuketimi
    print(f"Ödenecek tutar {toplamYakitUcreti} tl'dir.")
elif yakitTipi == "lpg":
    toplamYakitUcreti = lpgFiyat * toplamYakitTuketimi
    print(f"Ödenecek tutar {toplamYakitUcreti} tl'dir.")
else:
    print("Yanlış yakıt tipi")


