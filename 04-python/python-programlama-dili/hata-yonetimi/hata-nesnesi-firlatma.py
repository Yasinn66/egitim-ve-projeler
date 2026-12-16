# x = 10

# if x < 15:
#     raise ValueError("x 15'ten küçük olamaz")

def renklendir(renk):
    renkler = ("mavi","kırmızı","sarı","siyah","beyaz","yeşil")

    if type(renk) is not str:
        raise TypeError("renk bilgisi str olmalı")
    if renk not in renkler:
        raise ValueError("hatalı renk türü")

    print(renk)

try:
    renklendir("kırmızı")
    renklendir(23)
except Exception as x:
    print(x)
    