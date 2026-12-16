# Aritmatik operatörlerle + , - , * , / yapılabilir.
# ayrıca // ile tam sayıya bölüm yapılabilir
# ÖRNEK
c = 10 / 3
print(c)
d = 10 // 3
print(d)

# ** ile sayının üssü alınabilir
# ÖRNEK
b = 3 ** 2
print(b)

# % işaretiyle sayının MOD u alınabilir yani bölümünden kalan
# % bunun sayesinde bir sayının çift mi tek mi olduğunu anlayabiliriz
# ÖRNEK
a = int(input("Sayı giriniz: "))
sonuc = a % 2
if sonuc == 0:
    print("Girdiğiniz sayı çifttir.")
else:
    print("Girdiğiniz sayı tektir.")