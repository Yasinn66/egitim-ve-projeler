urunler = [
    {"urunAdi":"Hp Victus","fiyat":32999},
    {"urunAdi":"Lenovo ThinkPad","fiyat":25499},
    {"urunAdi":"Apple Macbook","fiyat":49999},
    {"urunAdi":"Huawei Matebook","fiyat":26999},
    {"urunAdi":"Casper Nirvana","fiyat":20000}]

# ÖRNEK 1
for urun in urunler:
    print(f"{urun['urunAdi']} marka ürünün fiyatı {urun['urunAdi']} Türk Lirasıdır.")

# ÖRNEK 2
toplam = 0
for urun in urunler:
    toplam += urun['fiyat']
print(f"Ürünlerin toplamı: {toplam}")

# ÖRNEK 3
print("40000 ile 25000 tl arasındaki ürünler:")
for urun in urunler:
    if urun["fiyat"] < 40000 and 25000 < urun["fiyat"]:
        print(urun["urunAdi"])

# ÖRNEK 4
kelime = input("Aramak istediğiniz ürün: ")
print("Bulunan ürünler:")

for urun in urunler:
    if urun["urunAdi"].lower().find(kelime.lower()) > -1:
        print(urun["urunAdi"])