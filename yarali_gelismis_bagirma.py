#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
YARALI GELİŞMİŞ BAĞIRMA MODÜLÜ
Bu dosya yaralıdır. Lütfen dikkatli kullanın.
Bazı kısımlar kırık, bazı kısımlar eksik, bazı kısımlar da sadece acı çekiyor.
"""

import random
# import time   # bu satır yaralı olduğu için yorum satırı yapıldı

class YaraliBagirici:
    def __init__(self):
        self.guclu_komutlar = [
            "GÖKYÜZÜ SENİ ÇAĞIRIYORUM AMA SESİM KISIK",
            "YAĞMUR YAĞ AMA BU SEFER DOĞRU YERDE",
            # buraya daha fazla komut eklenecekti ama yaralandı
        ]
        self.yanitlar = [
            "Gökyüzü: 'Ağır yaralıyım, sonra konuşalım...'",
            "Gökyüzü: 'Bu emir de yaralı geldi, anlayamadım'",
        ]

    def bagir_ama_yarali(self, komut=None):
        print("YARALI BAĞIRMA PROTOKOLÜ BAŞLIYOR...")
        print("(Uyarı: Bu fonksiyon yaralıdır, beklenmedik davranışlar sergileyebilir)")
        
        if komut is None:
            komut = random.choice(self.guclu_komutlar)
        
        print(f"SEN (yaralı sesle): {komut}")
        
        # burada time.sleep olmalıydı ama import yaralı olduğu için yok
        # time.sleep(2)
        
        yanit = random.choice(self.yanitlar)
        print(yanit)
        
        # aşağıdaki satır bilerek hatalı bırakıldı
        print("İşlem tamamlandı" + 123)  # TypeError gelecek, çünkü yaralı

        return "başarısız ama cesur deneme"

# Ana kısım da yaralı
if __name__ == "__main__":
    bagirici = YaraliBagirici()
    bagirici.bagir_ama_yarali()
    # print("Her şey yolunda")  # bu satır da yaralı, yorumda kaldı
