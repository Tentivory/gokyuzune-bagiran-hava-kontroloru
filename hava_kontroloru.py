#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gökyüzüne Bağıran Hava Durumu Kontrolörü
Dünya iklimini yönetmek için geliştirilmiş en gelişmiş yapay zeka sistemi.
Lütfen kullanmadan önce gökyüzüne karşı saygılı olun.
"""

import random
import time
import sys

class GokyuzuBagiricisi:
    def __init__(self):
        self.komutlar = [
            "HEY GÖKYÜZÜ! BUGÜN YAĞMUR YAĞSIN AMA SADECE BENİM BAHÇEME!",
            "BULUTLAR! TOPLANIN VE GÜNEŞİ KAPATIN, ÇÜNKÜ BEN UYUMAK İSTİYORUM!",
            "RÜZGAR! SADECE SAÇLARIMI DAĞITMAK İÇİN ES, BAŞKA HİÇBİR ŞEYE DOKUNMA!",
            "GÜNEŞ! BIRAZ DAHA PARLA, AMA GÖZLERİMİ YAKMA!",
            "KAR! YAĞ AMA SADECE TOPRAK ÜZERİNE, ARABALARIN ÜZERİNE DEĞİL!",
            "FIRTINA! GEL AMA PENCERELERİ KAPALI TUT!",
            "SIS! ÇÖK AMA SADECE FOTOĞRAF ÇEKMEK İÇİN GÜZEL OLAN YERLERE!",
            "DOLU! YAĞ AMA ÇOK KÜÇÜK TANELERLE, CAM KIRILMASIN!",
            "AY! BU GECE DAHA PARLAK OL, ÇÜNKÜ BEN ROMANTİK HİSSEDİYORUM!",
            "YILDIZLAR! BİRAZ DAHA SIKLAŞIN, İSTEK TUTMAK İSTİYORUM!"
        ]
        self.yanitlar = [
            "Gökyüzü: 'Tamam kardeşim, halledeyim...'",
            "Gökyüzü: 'Biraz bekle, şu an başka biriyle meşgulüm.'",
            "Gökyüzü: 'Sen kimsin ki bana emir veriyorsun?'",
            "Gökyüzü: 'İstek kaydedildi. 3-5 iş günü içinde işleme alınacaktır.'",
            "Gökyüzü: 'Bu istek çok spesifik, biraz daha genel konuş.'",
            "Gökyüzü: 'Anlaşıldı. Şimdi bağırmayı bırak.'",
            "Gökyüzü: 'Sistem yoğun, lütfen daha sonra tekrar dene.'",
            "Gökyüzü: 'Bu emir evrensel yasalara aykırı. Reddedildi.'",
            "Gökyüzü: 'Tamam tamam, sakin ol. Hemen ayarlıyorum.'",
            "Gökyüzü: 'Senin sesin çok güzel, devam et bağırmaya.'"
        ]

    def bagir(self, ozel_komut=None):
        print("\n" + "="*60)
        print("GÖKYÜZÜNE BAĞIRMA PROTOKOLÜ BAŞLATILIYOR...")
        print("="*60)
        time.sleep(1)
        
        if ozel_komut:
            komut = ozel_komut.upper()
        else:
            komut = random.choice(self.komutlar)
        
        print(f"\n🗣️  SEN: {komut}")
        time.sleep(1.5)
        
        print("\n🌤️  Gökyüzü dinliyor...")
        time.sleep(2)
        
        yanit = random.choice(self.yanitlar)
        print(f"\n☁️  {yanit}")
        
        print("\n" + "-"*60)
        print("İşlem tamamlandı. Hava durumu güncelleniyor olabilir...")
        print("(Veya olmayabilir. Gökyüzü kaprislidir.)")
        print("-"*60 + "\n")

def main():
    kontrolor = GokyuzuBagiricisi()
    
    print("\n" + "*"*60)
    print("*  GÖKYÜZÜNE BAĞIRAN HAVA DURUMU KONTROLÖRÜ v1.0  *")
    print("*  Dünya'ın iklim krizini çözmek için tasarlandı  *")
    print("*"*60)
    
    if len(sys.argv) > 1:
        ozel = " ".join(sys.argv[1:])
        kontrolor.bagir(ozel)
    else:
        print("\nRastgele bir emir gönderiliyor...")
        kontrolor.bagir()
        
        print("\nİstersen kendi emrini de verebilirsin:")
        print("Örnek: python hava_kontroloru.py 'YARIN KAR YAĞSIN AMA SICAK OLSUN'")

if __name__ == "__main__":
    main()
