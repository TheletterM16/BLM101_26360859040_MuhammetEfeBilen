# Sanal Kapılar ile 4-Bit Tam Toplayıcı Simülatörü
# Öğrenci : Muhammet Efe Bilen
# Numara  : 26360859040
# Ders    : BLM101 - Bilgisayar Bilimine Giriş






#  1. Adım: AND,OR,XOR kapıları
#  Bu adımda kapıların hepsini bir fonksiyon olarak tanımladım



def AND(a,b):
    if a == b == 1:
        return 1
    else:
         return 0


def OR(a,b):
    if a == b == 0:
        return 0 
    else:
        return 1


def XOR(a,b):
    if a != b:
        return 1 
    else:
        return 0

# 2. Adım:Half adder
# 1. adımda yaptıgım fonksiyonları kullanarak yarım toplayıcı yaptım toplam ve elde bitini ürettim


def yarimtoplayici(a,b):
    t = XOR(a,b)
    e = AND(a,b)
    return t, e


# 3.Adım:Full adder
# Tam toplayıcı da yarım toplayıcıları birleştiricez ve toplam ve elde biti üreten bir fonksiyon yapıcaz

def tamtoplayici(a,b,carryin):
    t1, e1 = yarimtoplayici(a,b)
    t, e2 = yarimtoplayici(t1,carryin)
    carryout = OR(e1,e2)
    return t,carryout


# 4. Adım: Sayının girilmesi
# Kullanicidan sayiyi istiyecegiz, 4 haneden fazla veya azsa hata vereecek, rakamlar 1 ve 0 dan farkılysa hata 
# verecek,ekstra olarak yanlışlıkla boşluk kullanılırsa temizlemesi için strip fonksiyonunu kullandım
def kullanici_input(mesaj):
    while True:
        uzunluk = input(mesaj).strip()  #Boşluk girilirse temzilesin diye bunu da ekledim
        if len(uzunluk)  !=  4:
            print("Sayi 4 haneli olmalidir")
            continue
        dogru = True
        for rakam in uzunluk:
            if rakam != "0" and rakam != "1":    #uzunluk str formunda olduğu için 0 ve 1 i string olarak almak lazım
                dogru = False

        if not dogru:
                print("Sadece 0 ve 1 rakamlarini kullanin!")
                continue
        return uzunluk
           
# 5. Adım:Ripple-Carry mantığı, Döngü
# Bu adımda oluşturdugum fonksiyonları birleştirerek iki 4 bitlik sayıyı toplayan bir fonksiyon yazıcam


def anatoplayici(s1,s2):
    e = 0
    sonucb = []


    for i in range(3, -1, -1):
        a = int(s1[i])
        b = int(s2[i])
        carryin = e

        t, e = tamtoplayici(a,b,carryin)

        sonucb.insert(0, str(t))
        basamak = 3-i
        
          
        print("Basamak: 2^", basamak, "| A:", a, "B:", b, "Elde:", carryin, "-> Toplam:", t, "Yeni elde:", e)
    sonuc = "".join(sonucb)   #listedeki sayıları birleştirip 4 bitlik bir sayı yapar
    return sonuc, e
           

# 6. ve son adım: Ana program
# Şuana kadar yaptığım her şeyi birleştirerek ana programı yazıcam

def main():
    s1 = kullanici_input("1. Sayiyi girin(4 bitlik): ")
    s2 = kullanici_input("2. Sayiyi girin(4 bitlik): ")

    sonuc, sone = anatoplayici(s1,s2)


    
    print("1. sayi:", s1)
    print("2. sayi:", s2)
    print("4-bit sonuc:", sonuc)
    print("Nihai elde:", sone)

    if sone == 1:
        print("Tasma olustu! 5-bit sonuc:", sone, sonuc)
    else:
        print("Tasma olmadi, sonuc 4 bite sigdi.")
                               
main()
