a, b, c = 4, 8, (12,2)

# ÖRNEK 1
# sayi1 = input("1. sayıyı giriniz: ")
# sayi2 = input("2. sayıyı giriniz: ")
# orn1 = (int(sayi1) * int(sayi2)) - (a + b + c[0] + c[1])
# print(orn1)

# ÖRNEK 2
orn2 = (c[0]+c[1]) / b
print(orn2)

# ÖRNEK 3
orn3 = (a + b + c[0] + c[1]) % 7
print(orn3)

# ÖRNEK 4
orn4 = b ** a
print(orn4)

# ÖRNEK 5
d, *e, f = (2,4,6,8,13) # f = 13
orn5 = f ** 3
print(orn5)

# ÖRNEK 6
x, y, *z = (2,4,6,8,13) # z = (6,8,13)
print(z[0]+z[1]+z[2])
