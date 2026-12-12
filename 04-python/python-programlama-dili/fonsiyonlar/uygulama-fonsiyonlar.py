# ÖRNEK 1
def yazdir(text, adet):
    return text * adet

print(yazdir("naber ",3))

# ÖRNEK 2
def dikdortgen(kenar1,kenar2):
    alan = kenar1 * kenar2
    çevre = 2 * (kenar1 + kenar2)

    return f"Alan: {alan}   Çevre: {çevre}"

print(dikdortgen(1,1))

# ÖRNEK 3
def yaziTura():
    import random
    sayi = random.random()

    if sayi > 0.5:
        return "Tura"
    else:
        return "Yazı"
    
print(yaziTura())

# ÖRNEK 4
def asalBul(sayi1,sayi2):
    for sayi in range(sayi1,sayi2+1):
        if (sayi > 1):
            for i in range(2,sayi):
                if (sayi % i == 0):
                    break
            else:
                print(sayi)

asalBul(int(input("1. sayı: ")) , int(input("2. sayı: ")))

# ÖRNEK 5
def tamBolen(sayi):
    tamBolenler = []

    for i in range(2,sayi):
        if sayi % i == 0:
            tamBolenler.append(i)

    return tamBolenler

print(tamBolen(834))


