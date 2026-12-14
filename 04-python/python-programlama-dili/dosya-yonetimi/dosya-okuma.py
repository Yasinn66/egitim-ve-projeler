f = open("log.txt")

print(f.read())
print(f.read()) # sistem bir kere okuyunca aşağıda kalır

f.seek(0)       # böyle başa alınabilir
print(f.read())

print(f.closed) # txt kapalı mı bakar (false = kullanıma açık)
f.close()
print(f.closed) # şimdi txt kullanıma kapalı

print(f.read()) # bu nedenle okumuyor

# tekrar open("log.txt") diyerek açılır
# işimiz bitince kapatırız bellek kaplamasın

# ayrıca "r+" ile açarsan hem okuma hem yazma çalışır