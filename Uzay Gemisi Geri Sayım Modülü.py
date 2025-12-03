#yarışın başlamasına kalan süre
import time

def geri_sayim(baslangıc_sayisi):
    mevcut_sayi = baslangıc_sayisi
    print("Yarış Başlıyor...")
    while mevcut_sayi > 0:
        print(mevcut_sayi)
        if mevcut_sayi > 0:
            time.sleep(1)
        mevcut_sayi -= 1

    print("YARIŞ BAŞLADI")
geri_sayim(10)