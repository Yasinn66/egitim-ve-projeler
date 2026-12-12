hesaplar = [
    {"ad": "Ahmet Hami",
     "hesapNo": "21344",
     "bakiye": 34000,
     "ekHesap": 20000,
     "username": "ahmethami",
     "password": "1234"},
     {"ad": "Mahmut Günek",
     "hesapNo": "21544",
     "bakiye": 23000,
     "ekHesap": 30000,
     "username": "mahmutgünek",
     "password": "1234"}
]

def menu(hesap):
    print("\n")
    print(f"Merhaba {hesap['ad']}")

    print("1- Bakiye sorgulama")
    print("2- Para çekme")
    print("3- Para yatırma")

    islem = input("Yapmak istediğiniz işlem: ")

    if islem == "1":
        bakiyeSorgula(hesap)
    elif islem == "2":
        paraCek(hesap)
    elif islem == "3":
        paraYatir(hesap)
    else:
        print("Hatalı işlem numarası girdiniz.")

    menu(hesap)

def bakiyeSorgula(hesap):
    print("\n")
    print(f"bakiye: {hesap['bakiye']}")
    print(f"ek hesap: {hesap['ekHesap']}")
    print("-------------------------------")

def paraYatir(hesap):
    miktar = float(input("Yatırmak istediğiniz tutar: "))

    print(f"{miktar} tl hesaba yatırılacaktır.")
    onay = input("onaylıyor musunuz? (e/h): ")
    if onay == "e":
        hesap['bakiye'] += miktar
        print("işleminiz tamamlanmıştır.")
    else:
        print("işleminiz iptal edilmiştir.")


def paraCek(hesap):
    miktar = float(input("çekmek istediğiniz tutar: "))

    if hesap['bakiye'] >= miktar:
        hesap['bakiye'] -= miktar
        print("Paranızı alabilirsiniz.")
    else:
        toplam = hesap['bakiye'] + hesap['ekHesap']

        if toplam >= miktar:
            ekHesapKullanim = input("ek hesap kullanılsın mı? (e/h): ")

            if ekHesapKullanim == "e":
                kullanilcakMiktar = miktar - hesap['bakiye']
                hesap['bakiye'] = 0
                hesap['ekHesap'] -= kullanilcakMiktar
                print("Paranızı alabilirsiniz.")
            else:
                print("Yetersiz bakiye")
        else:
            print("Yetersiz bakiye")
            

def login():
    username = input("username girin: ")
    password = input("password girin: ")

    isLoggedIn = False

    for hesap in hesaplar:
        if hesap["username"]== username and hesap["password"]== password:
            isLoggedIn = True
            menu(hesap)
            break

    if not(isLoggedIn):
        print("username ya da password hatalı")

login()