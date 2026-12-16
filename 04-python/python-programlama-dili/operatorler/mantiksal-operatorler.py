#   and     her 2 koşulda True olursa True
#   or      2 koşuldan birinin True olmasıyla True
#   not     sonucun tersinini alır True sa False

x = 9
print((x > 5) and (x < 10)) # 2 doğru (True)

y = 11
print((x > 5) or (x < 10))  # 1 doğru (True)

print(not(x == y)) # cevabın tersini aldık
