# ÖRNEK 1
sayi1 = int(input("1. sayıyı giriniz: "))
sayi2 = int(input("2. sayıyı giriniz: "))
if sayi1 < sayi2:
    print("2. sayı , 1. sayıdan büyüktür.")
elif sayi1 == sayi2:
    print("Sayılar birbirine eşittir.")
else:
    print("1. sayı , 2. sayıdan büyüktür.")

# ÖRNEK 2
sayi = int(input("Sayı giriniz: "))
modu = sayi % 2
if modu == 1:
    print("Girilen sayı tektir.")
else:
    print("Girilen sayı çifttir")

# ÖRNEK 3
not1 = int(input("1. notu girin: "))
not2 = int(input("2. notu girin: "))
not3 = int(input("3. notu girin: "))

ort = round((not1 + not2 + not3) / 3 ,2)

if ort >= 50:
    print(f"Öğrenci {ort} not ortalaması ile başarılıdır.")
else:
    print(f"Öğrenci {ort} not ortalaması ile başarısızdır.")