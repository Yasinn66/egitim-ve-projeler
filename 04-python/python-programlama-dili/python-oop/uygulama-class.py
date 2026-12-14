class BankaHesabi:
    def __init__(self, hesapSahibi):
        self.hesapSahibi = hesapSahibi
        self.bakiye = 0.0

    def paraYatir(self, miktar):
        self.bakiye += miktar
        return self.bakiye

    def get_bakiye(self):
        return self.bakiye

    def paraCek(self, miktar):
        self.bakiye -= miktar
        return self.bakiye

hesap = BankaHesabi("Yasin Başer")

print(hesap.paraYatir(20000))
print(hesap.get_bakiye())
hesap.paraCek(10000)
print(hesap.get_bakiye())