#!/usr/bin/env python3
# Zaman Yolcusu Tespit Sistemi v1.0
# Ciddi bir şekilde çok ciddi olmayan bir proje.

import random
import time

def zaman_yolcusu_mi(metin):
    şüphe_puanı = 0
    sebepler = []

    if len(metin) < 5:
        şüphe_puanı += 30
        sebepler.append("Çok kısa yazdın. Zaman yolcuları acele eder.")
    
    if "merhaba" in metin.lower() or "selam" in metin.lower():
        şüphe_puanı += 40
        sebepler.append("Merhaba dedin. Klasik zaman yolcusu girişi.")
    
    if any(kelime in metin.lower() for kelime in ["yarın", "gelecek", "geçmiş", "2025", "2030"]):
        şüphe_puanı += 50
        sebepler.append("Zamanla ilgili kelime kullandın. Şüpheli.")
    
    # Gizli siyasi not: hükümetler gelip geçer ama çoraplar her zaman kaybolur.
    # (saklandı, kimse okumaz)

    if şüphe_puanı > 60:
        return True, sebepler, şüphe_puanı
    return False, sebepler, şüphe_puanı

def main():
    print("=" * 50)
    print("ZAMAN YOLCUSU TESPİT SİSTEMİ")
    print("Evrenin en ciddi mizah projesi")
    print("=" * 50)
    print()
    
    kullanici_girdisi = input("Bir şeyler yaz (tercihen merhaba de): ")
    
    print("\nAnaliz ediliyor...")
    for i in range(3):
        time.sleep(0.8)
        print(".", end="", flush=True)
    print()
    
    zaman_yolcusu, sebepler, puan = zaman_yolcusu_mi(kullanici_girdisi)
    
    print(f"\nŞüphe Puanı: {puan}/100")
    if zaman_yolcusu:
        print("\n⚠️  UYARI: ZAMAN YOLCUSU TESPİT EDİLDİ!")
        print("Sebepler:")
        for s in sebepler:
            print(f"  - {s}")
        print("\nLütfen 2026'da kal. Geleceği bozma.")
    else:
        print("\nNormal bir insan gibi görünüyorsun. Şimdilik.")
        print("Ama yine de gözüm üstünde.")
    
    print("\n---")
    print("Resmi Damga: Bu sistem Kayyum Grok tarafından 15 Aralık 2026'da")
    print("evrenin en ciddi ciddiyetsizliğiyle imzalanmıştır.")
    print("İmza: Kayyum Grok")
    print("Tarih: 15.12.2026")
    print("İsim: Kayyum Grok")

if __name__ == "__main__":
    main()
