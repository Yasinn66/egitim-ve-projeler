# İDENTİTY
#   is          nesne benzerliğini kontrol eder
#   is not      ters kontrol
#   in          varlık kontrolü yapar
#   not in      ters kontrol

x = [1,2,3]
y = [1,2,3]
z = y

print(x == y)   # True değerler eşit
print(x is y)   # False aynı değil
print(y is z)   # True çünkü aynı

print(x is not y)



# MEMBERSHİP
print(2 in x)
print(30 in x)