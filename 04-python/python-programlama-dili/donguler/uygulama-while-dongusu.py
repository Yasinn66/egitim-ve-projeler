# ÖRNEK 1
# bas = int(input("Başlangıç değeri giriniz: "))
# bit = int(input("Bitiş değeri giriniz: "))

# while (bas != bit):
#     mod = bas % 2
#     if mod == 0:
#         print(bas)
#     bas += 1

# ÖRNEK 2
# x = 99
# while x > 1:
#     print(x)
#     x -= 1

# ÖRNEK 3
# i = 0
# sayilar = []

# while i < 5:
#     sayi = int(input("Sayı giriniz: "))
#     sayilar.append(sayi)
#     i += 1
# sayilar.sort()
# print(sayilar)

# ÖRNEK 4
username = ""

while not username:
    username = input("Kullanıcı adı girin: ")
print("Kullanıcı adı: " + username)

