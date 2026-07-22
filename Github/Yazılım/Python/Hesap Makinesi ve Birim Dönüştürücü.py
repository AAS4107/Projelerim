print("Birim Dönüştürücü ve Hesap Makinesine Hoş Geldin")
print("1. Hesap Makinesi\n2. Birim Dönüştürücü")

ilkscm = input("Hangisini seçmek istiyorsun (1/2): ")

if ilkscm == "1":
    print("\n--- Hesap Makinesine Hoş Geldin ---")
    print("1. Toplama 2. Çıkarma 3. Çarpma 4. Bölme")
    hespscm = input("İşlem seçin (1/2/3/4): ")
    
    s1 = float(input("Birinci sayıyı gir: "))
    s2 = float(input("İkinci sayıyı gir: "))
    
    if hespscm == "1":
        print("Sonuç:", s1 + s2)
    elif hespscm == "2":
        print("Sonuç:", s1 - s2)
    elif hespscm == "3":
        print("Sonuç:", s1 * s2)
    elif hespscm == "4":
        if s2 != 0:
            print("Sonuç:", s1 / s2)
        else:
            print("Hata: Bir sayı 0'a bölünemez!")
    else:
        print("Geçersiz işlem seçimi.")


elif ilkscm == "2":
    print("\n--- Birim Dönüştürücüsüne Hoş Geldin ---")
    print("1. Uzunluk (Metre vb.)\n2. Sıvı (Litre vb.)\n3. Ağırlık (Gram vb.)")
    brscm = input("Kategori seçin (1/2/3): ")
 
    if brscm == "1":
        print("1. m - cm  2. cm - m  3. m - km  4. km - m  5. mm - cm  6. cm - mm")
        mscm = input("Seçiminiz: ")
        sayi = float(input("Değeri girin: "))
        if mscm == "1": print("Sonuç:", sayi * 100, "cm")
        elif mscm == "2": print("Sonuç:", sayi / 100, "m")
        elif mscm == "3": print("Sonuç:", sayi / 1000, "km") 
        elif mscm == "4": print("Sonuç:", sayi * 1000, "m")
        elif mscm == "5": print("Sonuç:", sayi / 10, "cm")
        elif mscm == "6": print("Sonuç:", sayi * 10, "mm")

    elif brscm == "2":
        print("1. cL - mL  2. mL - cL  3. L - mL  4. mL - L")
        lscm = input("Seçiminiz: ")
        sayi = float(input("Değeri girin: "))
        if lscm == "1": print("Sonuç:", sayi * 10, "mL")
        elif lscm == "2": print("Sonuç:", sayi / 10, "cL")
        elif lscm == "3": print("Sonuç:", sayi * 1000, "mL")
        elif lscm == "4": print("Sonuç:", sayi / 1000, "L")

    elif brscm == "3":
        print("1. kg - g  2. g - kg  3. g - mg  4. mg - g")
        ascm = input("Seçiminiz: ")
        sayi = float(input("Değeri girin: "))
        if ascm == "1": print("Sonuç:", sayi * 1000, "g")
        elif ascm == "2": print("Sonuç:", sayi / 1000, "kg")
        elif ascm == "3": print("Sonuç:", sayi * 1000, "mg")
        elif ascm == "4": print("Sonuç:", sayi / 1000, "g")

else:
    print("Hatalı giriş yaptın, lütfen 1 veya 2 seç.")