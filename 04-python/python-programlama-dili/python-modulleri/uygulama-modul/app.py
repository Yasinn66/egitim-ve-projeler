from methods import *

urunEkle("toyota",13000)

urunGuncelle(1,"isuzu",19980)

for i in urunleriGetir():
    print(f"Model: {i['urunAdi']}    Fiyat: {i['fiyat']}")
