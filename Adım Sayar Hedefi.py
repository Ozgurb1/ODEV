## 👟 Adım Sayar Hedefi


HEDEF_ADIM = 10000


toplam_adim = 0

print("🎯 Günlük adım hedefi: 10.000 adım.")
print("-" * 35)


while toplam_adim < HEDEF_ADIM:
    try:

        saatlik_adim_str = input("Bu saat kaç adım attınız? (Hedefe kalan: {}): ".format(HEDEF_ADIM - toplam_adim))


        saatlik_adim = int(saatlik_adim_str)


        if saatlik_adim < 0:
            print("❗ Adım sayısı negatif olamaz. Tekrar deneyin.")
            continue


        toplam_adim += saatlik_adim

        print(f"✅ Güncel toplam adım: {toplam_adim}")

    except ValueError:

        print("❌ Hata: Lütfen geçerli bir sayı girin.")

    print("-" * 35)


print("\n🎉 Tebrikler, günlük hedefe ulaştınız!")
print(f"Toplam atılan adım: {toplam_adim} adım.")