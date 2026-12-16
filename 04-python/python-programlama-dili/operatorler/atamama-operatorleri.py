a = 5

a = a + 5
print(a)
# veya
a += 5
print(a)

# aynı bu şekilde
#       -=
#       *=
#       /=
#       %=
#       //=
#       **=
# şekilinde her işlem türündede yapılabilir

b,*c = 12 ,13 ,14
# ya da
b,c = 12, (13, 14)
print(b ,"=b")
print(c ,"=c")

#ancak tek değere yazarsak otomatik tuple yapar
d = 15, 16, 66
print(d)