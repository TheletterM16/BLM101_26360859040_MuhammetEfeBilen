# BLM101 — Sanal Kapılar ile 4-Bit Tam Toplayıcı (Full Adder) Simülatörü

## Öğrenci Bilgileri

| Bilgi | Değer |
| :--- | :--- |
| **Üniversite / Bölüm** | Bursa Teknik Üniversitesi — Bilgisayar Mühendisliği |
| **Ders** | BLM101 — Bilgisayar Mühendisliğine Giriş |
| **Ad Soyad** | Muhammet Efe Bilen |
| **Öğrenci Numarası** | `26360859040` |
| **Proje Konusu** | **1. Proje — Sayısal Mantık ve Aritmetik Devreler (Full Adder Simülatörü)** |
| **Kitap Referansı** | J. Glenn Brookshear & Dennis Brylow, *Bilgisayar Bilimine Giriş (Computer Science: An Overview)* — Bölüm 2 (2.1 Bilgisayar Mimarisi - Kapılar ve Devreler) ve Bölüm 1 (Veri Depolama) |

---

## Proje Özeti

Bu proje, Python'ın hazır `+` toplama operatörünü **kullanmadan**, yalnızca temel sayısal mantık kapılarını (`AND`, `OR`, `XOR`) fonksiyon olarak kodlayıp bunları birbirine bağlayarak iki adet 4-bitlik ikilik (binary) sayıyı toplayan bir dijital devre simülatörüdür.

Program; gerçek bilgisayar işlemcilerinin Aritmetik Mantık Birimi (ALU) içindeki **Ripple-Carry (Dalgalı Elde)** toplayıcı mimarisini yazılım ortamında adım adım canlandırır.

---

## Depo (Repository) Yapısı

```text
BLM101_26360859040_MuhammetEfeBilen/
├── src/
│   └── full_adder_simulator.py   # 4-bit tam toplayıcı Python simülatörü
├── sunum.pdf                     # 30 sayfalık teorik ve uygulamalı proje sunumu
└── README.md                     # Proje dokümantasyonu
```

---

## Kurulum ve Çalıştırma

### Gereksinimler
- **Python 3.6 veya üzeri** (Herhangi bir harici kütüphane gerektirmez; yalnızca Python standart özellikleri kullanılır.)

### Çalıştırma Adımları
1. Depoyu bilgisayarınıza klonlayın veya indirin:
   ```bash
   git clone https://github.com/TheletterM16/BLM101_26360859040_MuhammetEfeBilen.git
   cd BLM101_26360859040_MuhammetEfeBilen
   ```
2. Simülatörü terminal / komut satırından çalıştırın:
   ```bash
   python src/full_adder_simulator.py
   ```
3. Programın istediği 4 haneli iki ikilik sayıyı (örneğin `1011` ve `0110`) girin.

---

## Proje Mimarisi ve Algoritmik Mantık

Bilgisayar donanımında toplama işlemi, tek bit üzerinde çalışan mantık kapılarının kademeli olarak birleştirilmesiyle gerçekleştirilir. Projedeki modüler mimari aşağıdan yukarıya (bottom-up) dört katmandan oluşur:

```text
Temel Kapılar (AND, OR, XOR)
        │
        ▼
Yarım Toplayıcı (yarimtoplayici)  → 2 bit toplar (A, B)
        │
        ▼
Tam Toplayıcı (tamtoplayici)      → 3 bit toplar (A, B, carryin)
        │
        ▼
4-Bit Ripple-Carry (anatoplayici) → 4 basamağı sağdan sola zincirler
```

### 1. Temel Mantık Kapıları (`AND`, `OR`, `XOR`)
Giriş ve çıkışları yalnızca `0` ve `1` tam sayıları olan üç temel kapı fonksiyonu tanımlanmıştır:

| `a` | `b` | `AND(a, b)` | `OR(a, b)` | `XOR(a, b)` |
| :-: | :-: | :-: | :-: | :-: |
| 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 | 1 |
| 1 | 0 | 0 | 1 | 1 |
| 1 | 1 | 1 | 1 | 0 |

### 2. Yarım Toplayıcı (`yarimtoplayici(a, b)`)
İki biti toplar ve `(t, e)` (toplam, elde) ikilisini döndürür:
- **Toplam (`t`):** `XOR(a, b)` (girişler farklıysa `1`, aynıysa `0`)
- **Elde (`e`):** `AND(a, b)` (yalnızca `1 + 1` durumunda `1`)

Önceki basamaktan gelen elde (`carryin`) girişine sahip olmadığı için tek başına çok basamaklı toplamada yeterli değildir.

### 3. Tam Toplayıcı (`tamtoplayici(a, b, carryin)`)
İki bit (`a`, `b`) ile önceki basamaktan gelen eldeyi (`carryin`) toplar. İki adet `yarimtoplayici` ve bir `OR` kapısının birleşiminden oluşur:

1. İlk `yarimtoplayici(a, b)` ile `t1` ve `e1` hesaplanır.
2. İkinci `yarimtoplayici(t1, carryin)` ile nihai `t` ve `e2` hesaplanır.
3. İki aşamadan herhangi birinde elde oluştuysa dışarıya aktarmak için `carryout = OR(e1, e2)` hesaplanır.

```text
a ──┐
    ├─[HA 1]── t1 ──┐
b ──┘    └── e1 ───┐ ├─[HA 2]── t
        carryin ───┼─┘    └── e2 ──┐
                   └───────────────┴─[OR]── carryout
```

### 4. 4-Bit Ripple-Carry Toplayıcı (`anatoplayici(s1, s2)`)
- Başlangıçta elde `0` olarak ayarlanır (`e = 0`), çünkü en sağdaki $2^0$ basamağına dışarıdan gelen bir elde yoktur.
- `for i in range(3, -1, -1):` döngüsü ile en anlamsız bitten (indeks `3`) en anlamlı bite (indeks `0`) doğru sağdan sola ilerlenir.
- Her basamakta `tamtoplayici(a, b, carryin)` çağrılır. Üretilen `t` biti `sonucb.insert(0, str(t))` ile sonuç listesinin başına yerleştirilir; çıkan elde değeri ise bir sonraki basamağın `carryin` girişine aktarılır.
- Döngü tamamlandığında 4-bitlik sonuç `"".join(sonucb)` ile metne dönüştürülür ve son basamaktan taşan nihai elde (taşma / overflow biti) ile birlikte döndürülür.

### Fonksiyon Özeti

| Fonksiyon | Görevi |
| :--- | :--- |
| `AND(a, b)` | İki giriş de `1` ise `1`, aksi halde `0` döndürür. |
| `OR(a, b)` | İki giriş de `0` ise `0`, aksi halde `1` döndürür. |
| `XOR(a, b)` | Girişler farklıysa `1`, aynıysa `0` döndürür. |
| `yarimtoplayici(a, b)` | İki biti toplayarak `(t, e)` üretir. |
| `tamtoplayici(a, b, carryin)` | İki yarım toplayıcı ve bir `OR` kapısı ile `(t, carryout)` üretir. |
| `kullanici_input(mesaj)` | Kullanıcıdan 4 haneli, yalnızca `0` ve `1` içeren geçerli bir ikilik sayı alır. |
| `anatoplayici(s1, s2)` | Ripple-Carry mantığıyla 4 biti sağdan sola toplar, her adımı konsola yazar. |
| `main()` | Kullanıcıdan iki sayıyı alır, `anatoplayici` çağırır ve sonucu/taşmayı ekrana yazar. |

---

## Örnek Çalışma Çıktısı

Girdi olarak `1011` (onluk `11`) ve `0110` (onluk `6`) verildiğinde programın konsol çıktısı:

```text
1. Sayiyi girin(4 bitlik): 1011
2. Sayiyi girin(4 bitlik): 0110
Basamak: 2^ 0 | A: 1 B: 0 Elde: 0 -> Toplam: 1 Yeni elde: 0
Basamak: 2^ 1 | A: 1 B: 1 Elde: 0 -> Toplam: 0 Yeni elde: 1
Basamak: 2^ 2 | A: 0 B: 1 Elde: 1 -> Toplam: 0 Yeni elde: 1
Basamak: 2^ 3 | A: 1 B: 0 Elde: 1 -> Toplam: 0 Yeni elde: 1
1. sayi: 1011
2. sayi: 0110
4-bit sonuc: 0001
Nihai elde: 1
Tasma olustu! 5-bit sonuc: 1 0001
```
