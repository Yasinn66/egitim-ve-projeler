
not1 = float(input("1. yazılı notunuzu giriniz: "))
not2 = float(input("2. yazılı notunuzu giriniz: "))
not3 = float(input("Sözlü notunuzu giriniz: "))
ort = (not1 + not2 + not3) / 3

if 0 <= ort and ort < 25:
    print(f"Ortalamanız {ort} ve 5 üzerinden 0")
elif 25 <= ort and ort < 45:
    print(f"Ortalamanız {ort} ve 5 üzerinden 1")
elif 45 <= ort and ort < 55:
    print(f"Ortalamanız {ort} ve 5 üzerinden 2")
elif 55 <= ort and ort < 70:
    print(f"Ortalamanız {ort} ve 5 üzerinden 3")
elif 70 <= ort and ort < 85:
    print(f"Ortalamanız {ort} ve 5 üzerinden 4")
elif 85 <= ort and ort <= 100:
    print(f"Ortalamanız {ort} ve 5 üzerinden 5")
else:
    print("Hatalı not girişi tekrar deneyiniz.")