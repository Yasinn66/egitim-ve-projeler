#   UYGULAMA 1
r = float(input("Dairenin yarıçapını veriniz: "))
alan = 3.14 * r * r
cevre = 2 * 3.14 * r
print("Dairenin alanı: " + str(alan) + "    Dairenin çevresi: " + str(cevre))

#   UYGULAMA 2
km = float(input("Km bilgisi giriniz: "))
mil = km / 1.609344
mil = round(mil,2)
print(str(km) + " km = " + str(mil) + " mil")
