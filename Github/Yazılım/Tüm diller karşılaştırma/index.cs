using System;

class Program {
    static void Main() {
        Console.Write("1. Sayıyı girin: ");
        double sayi1 = Convert.ToDouble(Console.ReadLine());

        Console.Write("2. Sayıyı girin: ");
        double sayi2 = Convert.ToDouble(Console.ReadLine());

        Console.Write("İşlem seçin (+, -, *, /): ");
        string islem = Console.ReadLine();

        switch (islem) {
            case "+": Console.WriteLine($"Sonuç: {sayi1 + sayi2}"); break;
            case "-": Console.WriteLine($"Sonuç: {sayi1 - sayi2}"); break;
            case "*": Console.WriteLine($"Sonuç: {sayi1 * sayi2}"); break;
            case "/": 
                if (sayi2 != 0) Console.WriteLine($"Sonuç: {sayi1 / sayi2}");
                else Console.WriteLine("Hata! Sıfıra bölünemez.");
                break;
            default: Console.WriteLine("Geçersiz işlem!"); break;
        }
    }
}