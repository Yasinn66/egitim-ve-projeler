yemeks = {
    "yemekAdi":"pilav",
    "yemekMal":"pirinç",
    "yemekFoto":"jpg1"
}

# access (erişim)
print(yemeks["yemekAdi"])
print(yemeks.get("yemekAdi"))
print(yemeks.keys())
print(yemeks.values())
print(yemeks.items())

# update
yemeks["yemekAdi"] = "sütlaç"   # böyle item key değiştirilir
print(yemeks.items())

yemeks["yemekMal2"] = "süt"     # böyle yeni item eklenir
print(yemeks) 

yemeks.update({"yemekFoto2":"jpg2"})   # bu da caizdir
print(yemeks)

# delete
yemeks.pop("yemekMal2") # istenilen itemi siler
print(yemeks)

yemeks.popitem()        # son eklenen itemi siler
print(yemeks)