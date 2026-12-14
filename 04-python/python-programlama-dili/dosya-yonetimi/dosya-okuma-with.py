with open("log.txt") as f:
    print(f.read())
    
    print(f.tell())   # kaçıncı karakterde olduğunu söyler
    f.seek(0)
    print(f.read(3))  # 3 karakter oku , demek 
    print(f.tell())
    print("\n")
    
# with ile yapılırsa işlem sonunda f.close() gerekmez
print(f.closed) # True


with open("log.txt") as f:
    for i in f:
        # print(i) : her satırı ayrı ayrı okur
        # ve aralarında boşluk bırakır bırakmaması için
        print(i, end="")

print("\n")

try:
    with open("log2.txt") as f:
        print(f)
except FileNotFoundError as x:
    print("dosya okuma hatası")

    # normalde "log2.txt" yok o nedenle hata almam lazım ama 
    # "FileNotFoundError" isimli hata geldiğinde onu x'e değişken ata ve
    # "dosya okuma hatası" yaz dedik bu sayede terminalden hata almadan hatayı anladık
