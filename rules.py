
def vital_kontrol(hasta):
    kirmizi = False
    sari = False
    gerekceler =[]
    
    for key, value in hasta.items():
        if value is not None:
            if key == "oksijen":
                if value < 90:
                    kirmizi = True
                    gerekceler.append(f"Oksijen seviyesi kritik (SpO2 %{value})")
                elif value >= 90 and value <= 94:
                    sari = True
                    gerekceler.append(f"Oksijen seviyesi düşük (SpO2 %{value})")
                    
            if key == "nabiz":
                if value < 45 or value > 130:
                    kirmizi = True
                    gerekceler.append(f"Nabız seviyesi kritik ({value} atım/dk)")
                elif value >= 45 and value <= 54 or value >= 101 and value <= 130:
                    sari = True
                    gerekceler.append(f"Nabız sınır dışı ({value} atım/dk)")

            if key == "buyuk_tansiyon":
                if value < 85 or value >= 180:
                    kirmizi = True
                    gerekceler.append(f"Büyük tansiyon kritik ({value} mmHg)")
                elif value >= 85 and value <= 94 or value >= 150 and value <= 179:
                    sari = True
                    gerekceler.append(f"Büyük tansiyon sınır dışı ({value} mmHg)")

            if key == "kucuk_tansiyon":
                if value < 50 or value >= 110:
                    kirmizi = True
                    gerekceler.append(f"Küçük tansiyon kritik ({value} mmHg)")
                elif value >= 95 and value <= 109:
                    sari = True
                    gerekceler.append(f"Küçük tansiyon yüksek ({value} mmHg)")

            if key == "ates":
                if value < 35.0 or value >= 40.0:
                    kirmizi = True
                    gerekceler.append(f"Vücut sıcaklığı kritik ({value} °C)")
                elif value >= 38.0 and value <= 39.9:
                    sari = True
                    gerekceler.append(f"Yüksek ateş ({value} °C)")

            if key == "solunum_hizi":
                if value < 10 or value > 30:
                    kirmizi = True
                    gerekceler.append(f"Solunum hızı kritik ({value}/dk)")
                elif value >= 21 and value <= 30:
                    sari = True
                    gerekceler.append(f"Solunum hızı yüksek ({value}/dk)")
    if kirmizi:
        return "Kırmızı", gerekceler
    elif sari:
        return "Sarı", gerekceler
    else:
        return "Yeşil", gerekceler

def travma_panik_suzgeci(sikayet):
    travma_var = False
    metin = sikayet.lower()
    travma_kelimeleri = ["bıçak", "silah", "bilinç kaybı", "bayıldı", "yoğun kanama", "nefes alamıyorum", "göğüs ağrısı", "trafik kazası"]
    panik_ifadeleri = ["ölüyorum", "hemen bakın", "acil bakın", "dava açarım", "lütfen", "dayanamıyorum"]
    for travma in travma_kelimeleri:
        if travma in metin:
            travma_var = True
    for ifade in panik_ifadeleri:
        metin = metin.replace(ifade, "")
    return travma_var, metin.strip()