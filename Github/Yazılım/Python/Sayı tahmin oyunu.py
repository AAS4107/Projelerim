import time
import random

while True:
    print("---Sayı Tahmin Etme Oyununa Hoş Geldin! ---")
    sayi = random.randint(0, 10)
    hak = 3 
    while hak > 0:
        print("Kalan Hak: " + str(hak))
        tahmin_yazisi = input("Tahmininizi girin (0-10) veya çıkmak için 'exit' yazın: ")
        
        if tahmin_yazisi == "exit":
            print("Oyundan çıkılıyor...")
            exit()

        tahmin = int(tahmin_yazisi)

        if 0 <= tahmin <= 10:
            if tahmin == sayi:
                print("Tebrikler! " + str(sayi) + " sayısını doğru bildin!")
                break
            else:
                hak = hak - 1
                
                if hak > 0:
                    if sayi > tahmin:
                        print("Yanlış! Sayı tahmininden daha BÜYÜK.")
                    else:
                        print("Yanlış! Sayı tahmininden daha KÜÇÜK.")
                else:
                    print("Haklarınız bitti! Kaybettiniz.")
                    print("Doğru cevap şuydu: " + str(sayi))
        else:
            print("Lütfen sadece 0 ile 10 arasında bir sayı girin!")

    print("\n3 saniye içinde yeni sayı belirlenecek...")
    time.sleep(3)