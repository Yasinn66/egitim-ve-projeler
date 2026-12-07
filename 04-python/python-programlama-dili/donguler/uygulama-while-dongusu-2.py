
devammi = "e"
ogrenciler = []
while devammi != "h":
    ogrenciNo = input("Öğrenci no: ")
    ogrenciAd = input("Öğrenci ad: ")
    ogrenciSoyad = input("Öğrenci Soyadı")

    ogrenciler.append({
        "ogrenciNo" : ogrenciNo,
        "ogrenciAd" : ogrenciAd,
        "ogrenciSoyad" : ogrenciSoyad
    })
    devammi = input("Devam mı? (e/h): ")
for ogrenci in ogrenciler:
    print(f"No:{ogrenci['ogrenciNo']}   Ad:{ogrenci['ogrenciAd']}   Soyad:{ogrenci['ogrenciSoyad']}")
