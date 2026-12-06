list1 = [1,2,3,4,5]     # değiştirebilir
tuple1 = (1,2,3,4,5)    # değiştirelemez sistem daha performanslı çalışır

print(type(list1))
print(type(tuple1))

list2 = tuple(list1)
print(type(list2))
# türünü değiştirebiliriz 2 yönlü şekildede