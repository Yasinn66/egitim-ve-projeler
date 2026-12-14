with open("markalar.txt","a") as file:
    file.write("6- bmw")

with open("markalar.txt","r+") as file:
    markalar = file.read()
    markalar = "1- isuzu\n" + markalar
    file.seek(0)
    file.write(markalar)

with open("markalar.txt","r+") as file:
    markalar = file.readlines()
    markalar.insert(2, "3- toyota\n")
    file.seek(0)
    file.writelines(markalar)