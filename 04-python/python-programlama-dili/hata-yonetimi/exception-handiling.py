while True:
    try:
        x = int(input("x: "))
        y = int(input("y: "))
        print(x / y)

    except (ZeroDivisionError,ValueError) as e:
        print("y sıfır olamaz, x ve ye sayı olmadır")
        print(e)    # e hangi hata olduğunu kaydeder istenile yerde kullanılabilir
    except:
        print("bilinmeyen hata")
    else:
        print("herşey yolunda")
        break       # else ile hiçbir hata alınmazsa ne yapılcağı belirlenir.
    finally:
        print("finally bloğu çalıştı")
        # bu blok her halükarda çalışmasını istediğimiz şeyler içindir.