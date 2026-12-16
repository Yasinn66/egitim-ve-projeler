import module

print(module.sayi)
print(module.renkler)
print(module.renkler[-1])
print(module.toplama)


# takma ad verilebilir
import module as m

print(m.toplama)


# veya içinden seçerek direk yazma
from module import sayi,renkler

print(sayi)
print(renkler[-2])


# ya da herşey seçilebilir
from module import *
    
print(toplama)
