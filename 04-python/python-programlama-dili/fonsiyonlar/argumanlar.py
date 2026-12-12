def ekran(*args):
    print(type(args))
    print(args)

ekran()

def ekran(**kwargs):
    print(type(kwargs))
    print(kwargs)

    for key,value in kwargs.items():
        print(f"{key}: {value}")
    

ekran(display="rgb",display2="neon")

def fonk(a,b,c,*args,**kwargs):
    print(a)
    print(b)
    print(c)
    print(args)
    print(kwargs)

fonk(11,22,33,34,35,key1="asdf",key2="wert")
 
    

