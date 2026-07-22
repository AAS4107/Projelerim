#include <Wire.h>
#include <LiquidCrystal_I2C.h>
#include <Servo.h>

LiquidCrystal_I2C lcd(0x27, 16, 2);
Servo vanaServosu; // Servo motor nesnesi

// Pin Tanımlamaları
const int servoPin = 9;
const int saatButonPin = 4;
const int dkButonPin = 5;

// Zaman Değişkenleri
int saat = 0;
int dakika = 0;
int saniye = 0;

// Sulama Ayarları
const int sulamaSaati = 8;         // Her gün saat 08:00'de sula
const int sulamaDakikasi = 0;
const int sulamaSuresiDakika = 10;    // 10 dakika boyunca sula

bool sulamaAktif = false;
int sulamaBitisDakikasi = 0;
unsigned long eskiZaman = 0;

void setup() {
  vanaServosu.attach(servoPin);
  vanaServosu.write(0); // Başlangıçta vanayı kapalı konuma getir (0 derece)

  pinMode(saatButonPin, INPUT_PULLUP);
  pinMode(dkButonPin, INPUT_PULLUP);

  lcd.init();
  lcd.backlight();
  eskiZaman = millis();
}

void loop() {
  // --- 1. BUTONLAR İLE SAAT AYARLAMA ---
  if (digitalRead(saatButonPin) == LOW) {
    saat++;
    if (saat >= 24) saat = 0;
    delay(200); 
  }
  
  if (digitalRead(dkButonPin) == LOW) {
    dakika++;
    saniye = 0; 
    if (dakika >= 60) dakika = 0;
    delay(200);
  }

  // --- 2. YAZILIMSAL SAAT SAYACI ---
  if (millis() - eskiZaman >= 1000) {
    eskiZaman += 1000;
    saniye++;
    
    if (saniye >= 60) {
      saniye = 0;
      dakika++;
      
      if (dakika >= 60) {
        dakika = 0;
        saat++;
        
        if (saat >= 24) {
          saat = 0;
        }
      }
    }
  }

  // --- 3. SERVO VANA KONTROLÜ ---
  if (!sulamaAktif) {
    // Sulama zamanı geldi mi?
    if (saat == sulamaSaati && dakika == sulamaDakikasi && saniye == 0) {
      vanaServosu.write(180); // Servoyu 180 dereceye getir (VANAYI AÇ)
      sulamaAktif = true;
      sulamaBitisDakikasi = dakika + sulamaSuresiDakika;
      
      if (sulamaBitisDakikasi >= 60) {
        sulamaBitisDakikasi -= 60;
      }
      lcd.clear();
    }
  } else {
    // Sulama süresi bitti mi?
    if (dakika == sulamaBitisDakikasi && saniye == 0) {
      vanaServosu.write(0); // Servoyu 0 dereceye getir (VANAYI KAPAT)
      sulamaAktif = false;
      lcd.clear();
    }
  }

  // --- 4. LCD EKRANA YAZDIRMA ---
  lcd.setCursor(0, 0);
  lcd.print("Saat: ");
  if (saat < 10) lcd.print("0");
  lcd.print(saat);
  lcd.print(":");
  if (dakika < 10) lcd.print("0");
  lcd.print(dakika);
  lcd.print(":");
  if (saniye < 10) lcd.print("0");
  lcd.print(saniye);

  lcd.setCursor(0, 1);
  if (sulamaAktif) {
    lcd.print("VANA ACIK (SULA)");
  } else {
    lcd.print("Sistem Hazir... ");
  }
}