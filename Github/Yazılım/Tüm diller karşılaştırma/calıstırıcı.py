import os
import subprocess
import time
from datetime import datetime

# Tüm dillerin en kararlı ve optimize kaynak kodları
KODLAR = {
    "index.py": "import sys\ns1, s2, isl = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3]\nprint(s1+s2 if isl=='+' else s1-s2 if isl=='-' else s1*s2 if isl=='*' else s1/s2 if s2!=0 else 'Hata')",
    "index.js": "const s1=parseFloat(process.argv[2]), s2=parseFloat(process.argv[3]), isl=process.argv[4];\nconsole.log(isl==='+'?s1+s2:isl==='-'?s1-s2:isl==='*'?s1*s2:s2!==0?s1/s2:'Hata');",
    "index.go": "package main\nimport (\"fmt\";\"os\";\"strconv\")\nfunc main(){\nif len(os.Args)<4{return};\ns1,_:=strconv.ParseFloat(os.Args[1],64);s2,_:=strconv.ParseFloat(os.Args[2],64);isl:=os.Args[3]\nif isl==\"+\"{fmt.Println(s1+s2)}else if isl==\"-\"{fmt.Println(s1-s2)}else if isl==\"*\"{fmt.Println(s1*s2)}else if isl==\"/\"{if s2!=0{fmt.Println(s1/s2)}else{fmt.Println(\"Hata\")}} }",
    "index.rs": "fn main(){\nlet a:Vec<String>=std::env::args().collect();if a.len()<4{return;};\nlet s1:f64=a[1].parse().unwrap_or(0.0);let s2:f64=a[2].parse().unwrap_or(0.0);\nmatch a[3].as_str(){\"+\"=>println!(\"{}\",s1+s2),\"-\"=>println!(\"{}\",s1-s2),\"*\"=>println!(\"{}\",s1*s2),\"/\"=>if s2!=0.0{println!(\"{}\",s1/s2)}else{println!(\"Hata\")},_=>{}}\n}",
    "index.c": "#include <stdio.h>\n#include <stdlib.h>\nint main(int c, char *v[]){\nif(c<4)return 0;\ndouble s1=atof(v[1]),s2=atof(v[2]);char i=v[3][0];\nif(i=='+')printf(\"%.2f\\n\",s1+s2);else if(i=='-')printf(\"%.2f\\n\",s1-s2);else if(i=='*')printf(\"%.2f\\n\",s1*s2);else if(i=='/'){(s2!=0)?printf(\"%.2f\\n\",s1/s2):printf(\"Hata\\n\");}\nreturn 0;}",
    "index.cpp": "#include <cstdio>\n#include <cstdlib>\nint main(int c, char *v[]){\nif(c<4)return 0;\ndouble s1=atof(v[1]),s2=atof(v[2]);char i=v[3][0];\nif(i=='+')printf(\"%.2f\\n\",s1+s2);else if(i=='-')printf(\"%.2f\\n\",s1-s2);else if(i=='*')printf(\"%.2f\\n\",s1*s2);else if(i=='/'){(s2!=0)?printf(\"%.2f\\n\",s1/s2):printf(\"Hata\\n\");}\nreturn 0;}"
}

GCC_PATH = r"C:\msys64\ucrt64\bin\gcc.exe"
GPP_PATH = r"C:\msys64\ucrt64\bin\g++.exe"
ARGS = ["10", "5", "+"]
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))

def main():
    print("--- 1. ADIM: Temiz Kaynak Kodları Yazılıyor ---")
    for isim, kod in KODLAR.items():
        with open(os.path.join(CURRENT_DIR, isim), "w", encoding="utf-8") as f:
            f.write(kod)
            
    print("\n--- 2. ADIM: Derleme İşlemleri Başlıyor ---")
    subprocess.run([GCC_PATH, os.path.join(CURRENT_DIR, "index.c"), "-o", os.path.join(CURRENT_DIR, "c_test.exe")], cwd=CURRENT_DIR)
    subprocess.run([GPP_PATH, os.path.join(CURRENT_DIR, "index.cpp"), "-o", os.path.join(CURRENT_DIR, "cpp_test.exe")], cwd=CURRENT_DIR)
    subprocess.run(["rustc", os.path.join(CURRENT_DIR, "index.rs"), "-o", os.path.join(CURRENT_DIR, "rs_test.exe")], cwd=CURRENT_DIR)
    subprocess.run(["go", "build", "-o", os.path.join(CURRENT_DIR, "go_test.exe"), os.path.join(CURRENT_DIR, "index.go")], cwd=CURRENT_DIR)

    print("\n--- 3. ADIM: Saf Hız Testi Başlıyor ---")
    sonuclar = []
    
    # PowerShell uyumluluğu için .\\ ekleyerek çağırıyoruz
    DIL_AYARLARI = {
        "index.c": [f".{os.sep}c_test.exe"] + ARGS,
        "index.cpp": [f".{os.sep}cpp_test.exe"] + ARGS,
        "index.go": [f".{os.sep}go_test.exe"] + ARGS,
        "index.rs": [f".{os.sep}rs_test.exe"] + ARGS,
        "index.py": ["python", os.path.join(CURRENT_DIR, "index.py")] + ARGS,
        "index.js": ["node", os.path.join(CURRENT_DIR, "index.js")] + ARGS
    }

    for dosya in sorted(DIL_AYARLARI.keys()):
        cmd = DIL_AYARLARI[dosya]
        
        # Gerçek exe kontrolü için absolute path kullanalım
        exe_kontrol_adi = dosya.split('.')[1] + "_test.exe" if dosya != "index.js" and dosya != "index.py" else ""
        if exe_kontrol_adi and not os.path.exists(os.path.join(CURRENT_DIR, exe_kontrol_adi)):
            sonuclar.append({"file": dosya, "status": "Derleme Hatası", "acilis": "--", "bitis": "--", "sure": "--"})
            continue

        acilis = datetime.now().strftime("%H:%M:%S.%f")[:-3]
        t0 = time.perf_counter()
        
        try:
            # shell=True ekleyerek PowerShell/CMD ortamında doğrudan ve güvenle çalışmasını sağladık
            p = subprocess.run(cmd, capture_output=True, text=True, timeout=3.0, cwd=CURRENT_DIR, shell=True)
            sure = (time.perf_counter() - t0) * 1000
            bitis = datetime.now().strftime("%H:%M:%S.%f")[:-3]
            status = "Başarılı" if p.returncode == 0 else "Hata"
        except subprocess.TimeoutExpired:
            bitis = datetime.now().strftime("%H:%M:%S.%f")[:-3]
            status = "Zaman Aşımı"
            sure = 3000.0

        sonuclar.append({"file": dosya, "status": status, "acilis": acilis, "bitis": bitis, "sure": f"{sure:.2f} ms"})

    print("\n" + "="*75)
    print(f"{'DOSYA ADI':<15} | {'DURUM':<12} | {'AÇILIŞ':<13} | {'BİTİŞ':<13} | {'AÇIK KALMA':<12}")
    print("="*75)
    for s in sonuclar:
        print(f"{s['file']:<15} | {s['status']:<12} | {s['acilis']:<13} | {s['bitis']:<13} | {s['sure']:<12}")
    print("="*75)

if __name__ == "__main__":
    main()