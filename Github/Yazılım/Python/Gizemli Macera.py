print("---Gizemli Orman Macerasi---")
isim = input("Adin ne? ")
print("Merhaba " + isim + "! Kendini karanlik bir ormanin derinliklerinde buldun.")
yol = input("Karşinda iki yol var. Sağ tarafa mi yoksa sol tarafa mi gitmek istersin " + isim + "?")
if yol == "sağ":
    print("Bir nehir kenarina vardin. Karşiya geçmek için bir kayik buldun ve kurtuldun " + isim + "!")
elif yol == "sol":
    print("Maalesef bir ayi ile karşilaştin ve ayi seni yedi " + isim + ".")
else:
    print("Geçersiz bir yön girdin ve ormanin derinliklerinde kayboldun " + isim + ".")