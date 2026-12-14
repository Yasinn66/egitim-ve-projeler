# class

class human:
    # method
    # attribute (property)
    def __init__(self, ad, soyad):     # selften sonra yazılanlar hep yeni girdi çeşiti ekler
        self.ad = ad
        self.soyad = soyad

    # method
    def get_human(self):
        return f"ad: {self.ad}\nsoyad: {self.soyad}\n"


# instance (nesne)
p1 = human("mehmet","karabasan")
p2 = human("adil","harç")
p3 = human("kamil","sütlü")

insanlar = [p1,p2,p3]

for insan in insanlar:
    print(insan.get_human())




