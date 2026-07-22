bakiye = 1000.0

def paracek(tutar):
    global bakiye 
    if tutar is None: return 
    
    if tutar <= 0:
        print("Hata: Çekilecek tutar 0'dan büyük olmalıdır!")
        return 
    
    if bakiye - tutar < 0:
        print(f"Yetersiz Bakiye! Mevcut bakiyeniz: {bakiye}")
    else:
        bakiye -= tutar
        print(f"İşlem Başarılı. Yeni Bakiyeniz: {bakiye}")

def parayatir(tutar):
    global bakiye
    if tutar is None: return 

    if tutar <= 0:
        print("Hata: Yatırılacak tutar 0'dan büyük olmalıdır!")
        return
    bakiye += tutar
    print(f"Yeni bakiye: {bakiye}")

def sayiyadonustur(metin_tutari):
    
    if metin_tutari.isdigit():
        return float(metin_tutari)
    else:
        print("Hata: Lütfen sadece pozitif tam sayılar giriniz!")
        return None

print("\n--- Bankamatiğe Hoş Geldiniz ---")

while True:
    secim = input("\nPara yatır (1) | Para çek (2) | Çıkış (3): ")
    
    if secim == "1":
        tutar_input = input("Yatırmak istediğiniz tutar: ")
        parayatir(sayiyadonustur(tutar_input))
    elif secim == "2":
        tutar_input = input("Çekmek istediğiniz tutar: ")
        paracek(sayiyadonustur(tutar_input))
    elif secim == "3":
        print("İyi günler dileriz.")
        break
    else:
        print("Hata: Geçersiz seçim yaptınız!")