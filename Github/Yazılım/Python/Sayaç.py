import time
sure = int(input("Süreyi başlatmak istediğiniz sayiyi girin "))
while sure > 0:
    print("Kalan süre: " + str(sure) + "sn")
    time.sleep(1)
    sure = sure - 1
print("Süre bitti!")
