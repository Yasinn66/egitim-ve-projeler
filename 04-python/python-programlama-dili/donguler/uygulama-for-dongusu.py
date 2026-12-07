sayilar = [3,5,7,2,12,32,45]

# ÖRNEK 1
for x in sayilar:
    print(x)

print("---------")

# ÖRNEK 2
for x in sayilar:
    if x % 3 == 0:
        print(x)

print("---------")

# ÖRNEK 3
toplam = 0
for x in sayilar:
    toplam += x
print(toplam)

print("---------")

# ÖRNEK 3
urunler = ["samsung s24","samsung s22","iphone 15","iphone 14"]
for u in urunler:
   index = (u.find("iphone"))
   if index > -1:
       print(u)

print("---------")

# ÖRNEK 4
adet = 0
for i in urunler:
    index = (i.find("samsung"))
    if index > -1:
        adet += 1
print(adet)