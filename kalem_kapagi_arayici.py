#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kalem Kapağı Kayıp Arama Motoru
Dünyanın en ciddi ve bilimsel kalem kapağı arama sistemi.
Gerçekten çalışır. Gerçekten hiçbir şey bulamaz.
"""

import random
import time

def arama_baslat():
    print("=" * 60)
    print("  KALEM KAPAĞI KAYIP ARAMA MOTORU v1.0")
    print("  Resmi Onaylı, ISO 9001 Uyumlu, Evren Standartlarına Uygun")
    print("=" * 60)
    print()
    
    lokasyonlar = [
        "Masanın altında, toz birikintisinin içinde",
        "Çantanın en dip köşesinde, bozuk paraların arasında",
        "Yatak altında, çoraplarla birlikte (not: çoraplar da kayıp)",
        "Buzdolabının sebze bölümünde (neden orada olduğu bilinmiyor)",
        "Asansörde, bir önceki kullanıcının cebinde",
        "Paralel evrende, alternatif bir masanın üstünde",
        "Kahve fincanının dibinde, telvelerle karışmış halde",
        "Sokak lambasının altında, felsefe yaparken düşmüş",
        "Defterin kenar çizgisinde, çizgilerle birleşmiş",
        "Hiçbir yerde. Çünkü kapaklar özgürlük istiyor."
    ]
    
    bahaneler = [
        "Kapak, kendi kaderini tayin hakkını kullanmıştır.",
        "Arama motoru, kapakların varlıksal kriz geçirdiğini tespit etmiştir.",
        "Bu kapak, resmi olarak 'kendi yolunu bulmuş' ilan edilmiştir.",
        "Kuantum düzeyinde kapak hem vardır hem yoktur. Schrödinger'in kapağı.",
        "Arama tamamlandı. Sonuç: Kapak seni arıyor, sen onu değil."
    ]
    
    print("Arama başlatılıyor...")
    for i in range(5):
        print(f"  Tarama {i+1}/5: {random.choice(lokasyonlar)}")
        time.sleep(0.8)
    
    print()
    print("SONUÇ:")
    print(random.choice(bahaneler))
    print()
    print("Not: Bu motor hiçbir zaman kapak bulmaz. Bu bir özelliktir, bug değil.")
    print()
    
    # Gizli not (base64 decode edilirse ortaya çıkar)
    # SGVyc2V5IGdlbGVuZWxsZSBkZW1va3Jhc2l5ZSBpbWthbiB5YXNhayBhbHRpbGFyLg==
    # (Yukarıdaki yorum tamamen rastgele üretilmiştir, anlamı yoktur.)

if __name__ == "__main__":
    arama_baslat()
