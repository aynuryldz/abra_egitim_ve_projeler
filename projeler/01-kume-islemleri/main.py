import json
import time

# JSON dosyasini okuma
def jsonOku(dosyaAdi):
    with open(dosyaAdi, "r", encoding="utf-8") as dosya:
        veriler = json.load(dosya)
    return veriler

# Verileri kontrol etme
def veriKontrol(veriler):
    if not isinstance(veriler, dict):
        raise ValueError("JSON verisi sozluk olmalidir.")
    if "A" not in veriler or "B" not in veriler:
        raise ValueError("A ve B listeleri bulunmalidir.")
    if not isinstance(veriler["A"], list) or not isinstance(veriler["B"], list):
        raise ValueError("A ve B liste olmalidir.")
    for sayi in veriler["A"] + veriler["B"]:
        if type(sayi) not in (int, float):
            raise ValueError("Listeler sadece sayilardan olusmalidir.")

# Listeleri kumelere donusturme
def kumeOlustur(veriler):
    kumeA = set(veriler["A"])
    kumeB = set(veriler["B"])
    return kumeA, kumeB

# Islem suresini hesaplama
def sureOlc(islem, kume1, kume2):
    baslangic = time.perf_counter()
    sonuc = islem(kume1, kume2)
    bitis = time.perf_counter()
    return sonuc, bitis - baslangic

# Kume islemlerini gerceklestirme
def kumeIslemleri(kumeA, kumeB):
    birlesim, birlesimSure = sureOlc(set.union, kumeA, kumeB)
    kesisim, kesisimSure = sureOlc(set.intersection, kumeA, kumeB)
    farkAB, farkABSure = sureOlc(set.difference, kumeA, kumeB)
    farkBA, farkBASure = sureOlc(set.difference, kumeB, kumeA)

    sonuclar = {
        "birlesim": {
            "sonuc": sorted(birlesim),
            "sure_saniye": birlesimSure
        },
        "kesisim": {
            "sonuc": sorted(kesisim),
            "sure_saniye": kesisimSure
        },
        "A-B": {
            "sonuc": sorted(farkAB),
            "sure_saniye": farkABSure
        },
        "B-A": {
            "sonuc": sorted(farkBA),
            "sure_saniye": farkBASure
        }
    }
    return sonuclar

# Sonuclari ekrana yazdirma
def sonuclariGoster(sonuclar):
    for islem, bilgi in sonuclar.items():
        print("\nIslem:", islem)
        print("Sonuc:", bilgi["sonuc"])
        print("Sure:", bilgi["sure_saniye"], "saniye")

# Sonuclari JSON dosyasina kaydetme
def jsonKaydet(sonuclar):
    with open("sonuclar.json", "w", encoding="utf-8") as dosya:
        json.dump(sonuclar, dosya, indent=4)

# Ana program
def main():
    print("--- KUMELERLE TEMEL ISLEMLER PROJESI ---")
    dosyaAdi = input("JSON dosyasinin adini giriniz: ").strip()

    if dosyaAdi in ("sonuclar.json", "./sonuclar.json", ".\\sonuclar.json"):
        print("Giris dosyasi sonuclar.json olamaz.")
        return

    try:
        veriler = jsonOku(dosyaAdi)
        veriKontrol(veriler)
        kumeA, kumeB = kumeOlustur(veriler)

        print("A listesi:", veriler["A"])
        print("B listesi:", veriler["B"])
        print("A kumesi:", kumeA)
        print("B kumesi:", kumeB)

        sonuclar = kumeIslemleri(kumeA, kumeB)
        sonuclariGoster(sonuclar)
        jsonKaydet(sonuclar)
        print("\nSonuclar JSON dosyasina kaydedildi.")

    except FileNotFoundError:
        print("Hata: Dosya bulunamadi.")
    except json.JSONDecodeError:
        print("Hata: JSON dosyasi hatali.")
    except ValueError as hata:
        print("Hata:", hata)
    except OSError:
        print("Hata: Dosya okunamadi veya yazilamadi.")

if __name__ == "__main__":
    main()