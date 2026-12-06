# indexlenemez yine daha performanslı
# sıralanamaz , güncellenemez
# eleman ekleme silme yapılabilir
# tekrarlanan elemanlar sadece 1 adet çıktı verir

meyve = {"elma","armut","muz","elma"}
print(type(meyve))
print(meyve)

for x in meyve:
    print(x)

print("elma" in meyve)

meyve.add("karpuz")
print(meyve)

meyve2 = {"elma","karpuz","kavun"}
meyve.update(meyve2)
print(meyve)            # birleştirir

meyve.remove("karpuz")  # yoksa hata verir
meyve.discard("armut")  # yoksa hata vermez
meyve.pop()             # rastgele siler
meyve.clear()           # hepsini siler
print(meyve)



