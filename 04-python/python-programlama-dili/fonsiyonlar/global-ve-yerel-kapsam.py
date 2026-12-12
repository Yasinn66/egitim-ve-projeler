# local scope (yerel kapsam)
# global scope (evrensel kapsam)

x = 123

def number():
    x = 321
    print(x)

number()    # local
print(x)    # global


x = 456

def number():
    global x    # bu satır x'i globaldekinden al der
    x = 654
    print(x)

number()    
print(x)    # şimdi ikiside aynı