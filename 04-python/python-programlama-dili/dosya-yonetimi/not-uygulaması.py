def notHesapla(satir):
    satir = satir[:-1]
    liste = satir.split(": ")

    ogrenciAdi = liste[0]
    notlar = liste[1].split(", ")

    not1 = int(notlar[0])
    not2 = int(notlar[1])
    not3 = int(notlar[2])

    ort = (not1 + not2 + not3) / 3

    if ort >= 90 and ort <= 100:
        harf = "AA"
    elif ort >= 80 and ort < 90:
        harf = "BA"
    elif ort >= 75 and ort < 80:
        harf = "BB"
    elif ort >= 70 and ort < 75:
        harf = "CB"
    elif ort >= 65 and ort < 70:
        harf = "CC"
    elif ort >= 60 and ort < 65:
        harf = "DC"
    elif ort >= 50 and ort < 60:
        harf = "DD"
    elif ort >= 40 and ort < 50:
        harf = "FD"
    elif ort >= 0 and ort < 40:
        harf = "FF"
    else:
        harf = "Hatalı not bilgisi"

    return f"{ogrenciAdi} harf notu: {harf} ({ort})\n"

def notGir():
    ad = input("öğrenci adı: ")
    soyad = input("öğrenci soyadı: ")
    not1 = input("1. notu: ")
    not2 = input("2. notu: ")
    not3 = input("3. notu: ")

    with open("sinav_notlari.txt","a") as file:
        file.write(ad + " " + soyad + ": " + not1 + ", " + not2 + ", " + not3 + "\n")

def notOku():
    with open("sinav_notlari.txt","r") as file:
        for satir in file:
            print(notHesapla(satir))

def notKaydet():
    with open("sinav_notlari.txt","r") as file:
        liste = []

        for satir in file:
            liste.append(notHesapla(satir))

        with open("sonuclar.txt","w") as file2:
            file2.writelines(liste)

while True:
    islem = input("1-Not gir\n2-Notları oku\n3-Notları kaydet\n4-Çıkış\nseçim: ")

    if islem == "1":
        notGir()
    elif islem == "2":
        notOku()
    elif islem == "3":
        notKaydet()
    elif islem == "4":
        break
    else:
        print("|Hatalı seçim|")