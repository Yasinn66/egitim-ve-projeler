sayilar = [23,2,45,6,7,45,11,3,90]
isimler = ["Ahmet","Mahmut","Ercan","Şehmuz"]

print(min(sayilar))
print(min(isimler))     # alfebetik olarak ilk kelime
print(max(isimler))     # alfebetik olarak son kelime

# Ekleme
sayilar.append(27)      # sonuna yeni eleman ekler
print(sayilar[-1])

isimler.insert(2,"Zafer")
print(isimler)          # istediğin indexe eleman ekler

sayilar.insert(-1,12)
print(sayilar)          #böyle yaparsan -1. ciyi sağa kaydırır onun yerine geçer

sayilar.insert(len(sayilar),13)
print(sayilar)          # ancak bu şekilde son eleman yerine yazılabilir

# Silme
sayilar.pop()
print(sayilar)          # default olarak son elemanı siler

sayilar.pop(-2)
print(sayilar)          # istediğimiz indexi seçebiliriz

isimler.remove("Zafer")
print(isimler)          # remove ile index değerinden değil direk isminden silebiliriz

# Sıralama
sayilar.sort()
print(sayilar)          # sort ile sıralanmış hale çevirebiliriz

sayilar.reverse()
print(sayilar)          # reverse ile terten sıralayabiliriz
# Aynı şekilde strler içinde geçerlidir alfabeye göre sıralar

# Sayma 
print(isimler.count("Şehmuz"))  # kaç adet olduğuna bakar

# Arama
print(isimler.index("Ercan"))   # isme göre index numarsını bulur

