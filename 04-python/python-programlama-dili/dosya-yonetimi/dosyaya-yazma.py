# "w" (write) yazma modu
# dosyayı konumda oluşturur
# dosya varsa onu siler yeni açar.

with open("dosya.txt","w") as file:
    file.write("Adil Kabataş\n")
    file.write("Şehmuz Yalacık\n")

with open("dosya.txt","r") as file:
    for i in file:
        print(i, end="")
        