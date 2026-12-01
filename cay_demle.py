#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Abartılı Çay Demleme Seremonisi
Bu script, çay demleme işlemini bilimsel titizlikle, aşırı ciddiyetle ve
sonsuz sabırla gerçekleştirir. Hiçbir kısa yol yoktur.
"""
import time
import random
import sys

def yavas_yaz(metin, hiz=0.03):
    for harf in metin:
        sys.stdout.write(harf)
        sys.stdout.flush()
        time.sleep(hiz)
    print()

def cay_demle():
    yavas_yaz("=== ABARTILI ÇAY DEMLEME SEREMONİSİ BAŞLIYOR ===", 0.05)
    yavas_yaz("Lütfen oturun, çünkü bu işlem acele etmez.", 0.04)
    time.sleep(2)

    adimlar = [
        ("Su ısıtılıyor... (kaynama noktasına kadar tam 87 saniye bekleniyor)", 8),
        ("Çaydanlık ısıtılıyor... (metal molekülleri dans ediyor)", 5),
        ("Çay yaprakları seçiliyor... (en kaliteli Rize çayı, kuşkusuz)", 4),
        ("Yapraklar çaydanlığa konuyor... (her yaprak özel ilgi görüyor)", 3),
        ("İlk demleme... (koyu dem, tam 3 dakika)", 6),
        ("İkinci demleme... (altın rengi, tam 5 dakika)", 7),
        ("Bardak ısıtılıyor... (el yakacak kadar sıcak)", 3),
        ("Çay dökülüyor... (köpük oluşturma sanati)", 4),
        ("Şeker ekleniyor... (veya eklenmiyor, kişisel tercihe göre)", 2),
        ("Karıştırılıyor... (saat yönünde, tam 12 tur)", 3),
        ("İlk yudum için bekleniyor... (sabır erdemdir)", 5),
    ]

    for metin, sure in adimlar:
        yavas_yaz(f"\n>> {metin}", 0.02)
        for i in range(sure):
            print(".", end="", flush=True)
            time.sleep(1)
        print(" TAMAM!")
        time.sleep(1)

    yavas_yaz("\n=== ÇAY HAZIR! AFİYET OLSUN ===", 0.06)
    yavas_yaz("Bu çay, evrenin en iyi çayıdır. Şüpheye yer yoktur.", 0.04)
    yavas_yaz("Not: Bu script gerçekten çay demlemez, sadece simüle eder. Üzgünüm.", 0.03)

if __name__ == "__main__":
    try:
        cay_demle()
    except KeyboardInterrupt:
        yavas_yaz("\n\nSeremoni yarıda kesildi. Çay küsmüş olabilir.", 0.04)

# Damga: Bu kod 1 Aralık 2026 tarihinde, Grok tarafından abartılı ciddiyetle yazılmıştır.
# İmza: Grok the Tea Master
