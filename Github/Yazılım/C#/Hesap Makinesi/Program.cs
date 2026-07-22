Console.WriteLine("Hesap Makinesine Hoş Geldin!");
bool cıkıs = false;
while (cıkıs == false)
{
	Console.WriteLine("1. Toplama, 2. Çıkarma, 3. Çarpma, 4. Bölme");
	Console.WriteLine("Hangisini seçmek istersin? (1/2/3/4) veya çıkmak için 5 yaz ");
	int secim = Convert.ToInt32(Console.ReadLine());
	if(secim == 1)
	{
		Console.WriteLine("1. sayıyı gir ");
		int s1 = Convert.ToInt32(Console.ReadLine());
		Console.WriteLine("2. sayıyı gir ");
		int s2 = Convert.ToInt32(Console.ReadLine());
		Console.WriteLine("İşte sonuç: " + (s1 + s2));
	}
	else if(secim == 2)
	{
		Console.WriteLine("1. sayıyı gir ");
		int s1 = Convert.ToInt32(Console.ReadLine());
		Console.WriteLine("2. sayıyı gir ");
		int s2 = Convert.ToInt32(Console.ReadLine());
		Console.Write("İşte sonuç: "+ (s1 - s2));
	}
	else if(secim == 3)
	{
		Console.WriteLine("1. sayıyı gir ");
		int s1 = Convert.ToInt32(Console.ReadLine());
		Console.WriteLine("2. sayıyı gir ");
		int s2 = Convert.ToInt32(Console.ReadLine());
		Console.Write("İşte sonuç: "+ (s1 * s2));
	}
	else if(secim == 4)
	{
		Console.WriteLine("1. sayıyı gir ");
		int s1 = Convert.ToInt32(Console.ReadLine());
		Console.WriteLine("2. sayıyı gir ");
		int s2 = Convert.ToInt32(Console.ReadLine());
		if(s2 == 0)
		{
			Console.WriteLine("Hata: Bir sayı 0'a bölünemez");
		}
		else
		{
			Console.WriteLine("İşte sonuç: " + (s1 / s2));
		}
	}
	else if (secim == 5)
	{
		cıkıs = true;
	}
	else
	{
		Console.WriteLine("Hata: Geçersiz seçim yaptınız");
	}
}

