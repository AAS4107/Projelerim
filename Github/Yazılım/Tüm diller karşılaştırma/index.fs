open System

[<EntryPoint>]
let main argv =
    printf "1. Sayıyı girin: "
    let sayi1 = Convert.ToDouble(Console.ReadLine())
    
    printf "2. Sayıyı girin: "
    let sayi2 = Convert.ToDouble(Console.ReadLine())

    printf "İşlem seçin (+, -, *, /): "
    let islem = Console.ReadLine()

    match islem with
    | "+" -> printfn "Sonuç: %f" (sayi1 + sayi2)
    | "-" -> printfn "Sonuç: %f" (sayi1 - sayi2)
    | "*" -> printfn "Sonuç: %f" (sayi1 * sayi2)
    | "/" -> 
        if sayi2 <> 0.0 then printfn "Sonuç: %f" (sayi1 / sayi2)
        else printfn "Hata! Sıfıra bölünemez."
    | _ -> printfn "Geçersiz işlem!"
    0