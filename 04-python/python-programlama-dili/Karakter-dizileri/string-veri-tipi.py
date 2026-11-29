kursAdi = "Pyton Programlama"
kursAciklama = "Güzel bir kurs"
kursSuresi = "15 saat"

mesaj = "Kurs Adı:" + kursAdi + "   " + "Kurs Açıklaması: " + kursAciklama + "    " + "Kurs Süresi: " + kursSuresi
print(mesaj)

print(mesaj[0])         # [] ile str içindeki bir karakter seçilebilir '0' ilk karakteri temsil eder
print(mesaj[-1])        # -1 ise sondan başa doğru sayar '-1 ,-2 ,-3'


#   STRİNG SLİCİNG

kurs = "Resim Kursu"

print(kurs[0])          # [] ile str içindeki bir karakter seçilebilir '0' ilk karakteri temsil eder
print(kurs[-3])         # -1 ise sondan başa doğru sayar '-1 ,-2 ,-3'

adet = len(kurs)        #11
print(adet)

print(kurs[0:5])        #Resim          0 dahil 5 numaralı karaktere kadar
print(kurs[:5])         #Resim          başını boş bırakmak '0' anlamına gelir

print(kurs[6:])         #Kursu          6. karakterden en sonuna kadar
print(kurs[-5:-1])      #Kurs           sondan 5. karakter ile sonuncu karaktere kadar (sonuncu dahil değil)

print(kurs[::2])        #RsmKru         ikişer ikişer baştan sona kadar
print(kurs[:5:2])       #Rsm            ikişer ikişer baştan 5 numaralı karaktere kadar
print(kurs[6::3])       #Ks             üçer üçer 6 numaralı karakterden sona kadar

print(kurs[::-1])       #usruK miseR    tersten baştan sona kadar yaz 


#   String Formatlama
ad = "Yasin"
soyad = "Yorulmaz"
yas = 43

msj = "Benim adım " + ad + " " + soyad + ". " + "Yaşım" + " " + str(yas) + "."
print(msj)              # Amele yöntemi

msj1 = "Benim adım {} {}. Yaşım {}.".format(ad, soyad, yas)
print(msj1)             # Bu kolay yöntem
#   {} boş bırakırsan yazma sırası ile gider
#   {s} içine harf yazıp değeride harfla eşleştirebilirsin [örn:s=soyad]
#   {2} yada normal kendi sıralama numarasını yazabilirsin [0'dan başlar!]

msj2 = f"{yas} yaşım var. Adım {ad} {soyad}."
print(msj2)             # En kolay yöntem 
#   GÖRÜYORSUN ANLATMAYA GEREK YOK f koyacan 
