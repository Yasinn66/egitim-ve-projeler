# value larda o anlık değer eşitlenir sonraki veriler değeri değiştirir
x = 10
y = 20
print(x,y)
x = y   # veri kopyalandı
print(x,y)
y = 30
print(x,y)

# referance da ise o verinin yolunu adresini kopyalarız ve sonraki işlemlerde ortak olur
a = ["armut","elma"]
b = ["armut","elma"]
a = b   # adres kopyalandı
a.append("muz")
print(a,b)

# liste kopyalama
listeA = ["abc","xyz"]
listeB = listeA.copy()  # yeni bir adres olarak kopyaladı
listeB = list(listeA)   # bu da 2. yöntem
listeA.append("uvyz")
print(listeA,listeB)
