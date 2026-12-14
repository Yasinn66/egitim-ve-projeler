# "a" (append) yeni dosya ekler eğer varsa tekrar ekleme yapar

with open("dosya2.txt","a") as file:
    file.write("birinci satır\n")
    # file.seek() ile cursor'u oynatamayız
    

