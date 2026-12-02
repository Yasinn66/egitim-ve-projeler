customers = ["sadikturan","ahmetyilmaz","cinarturan","yigitbilgi"]
orderTotals = [12000,13000,5000,15000]

# ÖRNEK 1
customers.append("sadikturan")
orderTotals.append(5000)
print(customers)
print(orderTotals)

# ÖRNEK 2
customers.pop()
orderTotals.pop()
print(customers)
print(orderTotals)

# ÖRNEK 3
print(f"{customers[0]} isimli müşterinin sipariş toplamı {orderTotals[0]} liradır")
print(f"{customers[1]} isimli müşterinin sipariş toplamı {orderTotals[1]} liradır")
print(f"{customers[2]} isimli müşterinin sipariş toplamı {orderTotals[2]} liradır")
print(f"{customers[3]} isimli müşterinin sipariş toplamı {orderTotals[3]} liradır")

# ÖRNEK 4
customers.sort()
print(customers)

# ÖRNEK 5
orderTotals.sort()
orderTotals.reverse()
print(orderTotals)

# ÖRNEK 6
print(min(orderTotals))

# ÖRNEK 7
print(customers.count("sadikturan"))

# ÖRNEK 8
customers.remove("ahmetyilmaz")
print(customers)

# ÖRNEK 9
customers.clear()
orderTotals.clear()
print(customers)
print(orderTotals)

# ÖRNEK 10
customer1 = (input("Müşteri adı: "))
order1 = (input("Sipariş tutarı: "))
customers.append(customer1)
orderTotals.append(float(order1))
print(customers)
print(orderTotals)
