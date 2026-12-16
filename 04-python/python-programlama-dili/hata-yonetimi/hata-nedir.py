

x = int(input("x: "))
print(x)
# bu örnekte int olamayacak bir değer verisek hata alırız





try:
    y = int(input("y: "))
    print(y)
except:
    print("hatalı girdi türü")
# bunu try içinde yaparsak hata alındığında vermesini istediğimiz çıktıyı except aracılığı ile yazdırabiliriz.