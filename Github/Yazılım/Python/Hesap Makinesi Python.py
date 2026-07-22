print("Hesap Makinesine Hos Geldiniz")
while True:
    print("1. Toplama, 2. Çıkarma, 3. Çarpma, 4. Bölme veya çıkmak için exit")
    secim = input("Yapmak istediğiniz işlemin numarasiini girin (1/2/3/4/exit) ")
    if secim == "1":
        s1 = float(input("Birinci sayiyi girin: "))
        s2 = float(input("Ikinci sayiyi girin: "))
        print("Sonuc:", s1 + s2)
    elif secim == "2":
        s1 = float(input("Birinci sayiyi girin: "))
        s2 = float(input("Ikinci sayiyi girin: "))
        print("Sonuc:", s1 - s2)
    elif secim == "3":
        s1 = float(input("Birinci sayiyi girin: "))
        s2 = float(input("Ikinci sayiyi girin: "))
        print("Sonuc:", s1 * s2)
    elif secim == "4":
        s1 = float(input("Birinci sayiyi girin: "))
        s2 = float(input("Ikinci sayiyi girin: "))
        if s2 != 0:
            print("Sonuc:", s1 / s2)
        else:
            print("Hata: Bir sayi 0'a bölünemez")
    elif secim == "exit":
        print("Çıkış yapılıyor...")
        break
    else:
        print("Hata: Listede olmayan bir sayiyi sectiniz")



    