# class

class product:
    # method
    # attribute (property)
    def __init__(self, ad, soyad):     # selften sonra yazılanlar hep yeni girdi çeşiti ekler
        self.ad = ad
        self.soyad = soyad


# instance (nesne)
p1 = product("mehmet","karabasan")
p2 = product("adil","harç")
p3 = product("kamil","sütlü")

insanlar = [p1,p2,p3]

for insan in insanlar:
    print(f"ad: {insan.ad}\nsoyad: {insan.soyad}\n")




