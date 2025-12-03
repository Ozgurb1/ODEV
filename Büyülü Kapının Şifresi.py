DOGRU_PAROLA = "PythonBüyüsü"
girilen_parola = ""

while girilen_parola != DOGRU_PAROLA:
    girilen_parola = input("Parolayı giriniz: ")
    if girilen_parola == DOGRU_PAROLA:
        print("Kapı açılıyor, hoşgeldiniz!")
    else:
        print("Yanlış parola, tekrar dene!")