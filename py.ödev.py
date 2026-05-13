import string
import secrets


def parola_uret(uzunluk, buyuk_harf, kucuk_harf, rakam, ozel_karakter):

    karakterler = ""

    if buyuk_harf:
        karakterler += string.ascii_uppercase

    if kucuk_harf:
        karakterler += string.ascii_lowercase

    if rakam:
        karakterler += string.digits

    if ozel_karakter:
        karakterler += string.punctuation

    if not karakterler:
        return "HATA: En az bir karakter türü seçmelisiniz."

    parola = ''.join(
        secrets.choice(karakterler)
        for _ in range(uzunluk)
    )

    return parola


print("=" * 40)
print("      GÜÇLÜ PAROLA ÜRETİCİ")
print("=" * 40)

try:

    uzunluk = int(input("Parola uzunluğu girin: "))

    if uzunluk < 4:
        print("Parola uzunluğu en az 4 olmalıdır.")
        exit()

    buyuk_giris = input("Büyük harf olsun mu? (E/H): ").lower()

    if buyuk_giris not in ["e", "h"]:
        print("Geçersiz giriş yaptınız!")
        exit()

    buyuk_harf = buyuk_giris == "e"

    kucuk_giris = input("Küçük harf olsun mu? (E/H): ").lower()

    if kucuk_giris not in ["e", "h"]:
        print("Geçersiz giriş yaptınız!")
        exit()

    kucuk_harf = kucuk_giris == "e"

    rakam_giris = input("Rakam olsun mu? (E/H): ").lower()

    if rakam_giris not in ["e", "h"]:
        print("Geçersiz giriş yaptınız!")
        exit()

    rakam = rakam_giris == "e"

    ozel_giris = input("Özel karakter olsun mu? (E/H): ").lower()

    if ozel_giris not in ["e", "h"]:
        print("Geçersiz giriş yaptınız!")
        exit()

    ozel_karakter = ozel_giris == "e"

    parola = parola_uret(
        uzunluk,
        buyuk_harf,
        kucuk_harf,
        rakam,
        ozel_karakter
    )

    print("\nOluşturulan Güçlü Parola:")
    print(parola)

except ValueError:
    print("Lütfen geçerli bir sayı giriniz.")
    