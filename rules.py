
def vital_kontrol(hasta):
    kirmizi = False
    sari = False
    gerekceler = []
    yas = hasta.get("yas", 20)

    # Yaş grubuna göre nabız ve solunum sınırları
    # Kaynak: ESI v4 Implementation Handbook (Gilboy vd., 2012, Bölüm 5 - Danger Zone Vitals, s. 34-38) ve NEWS2 (Royal College of Physicians, 2017)
    if yas is not None and yas < 3:
        nabiz_kirmizi_alt, nabiz_sari_alt, nabiz_sari_ust, nabiz_kirmizi_ust = 80, 90, 160, 180
        solunum_kirmizi_alt, solunum_sari_ust, solunum_kirmizi_ust = 18, 40, 50
        sistolik_kirmizi_alt = 70  # PALS pediatrik hipotansiyon alt sınırı
    elif yas is not None and yas <= 8:
        nabiz_kirmizi_alt, nabiz_sari_alt, nabiz_sari_ust, nabiz_kirmizi_ust = 60, 70, 140, 160
        solunum_kirmizi_alt, solunum_sari_ust, solunum_kirmizi_ust = 14, 30, 40
        sistolik_kirmizi_alt = 75  # PALS pediatrik hipotansiyon alt sınırı
    else:
        nabiz_kirmizi_alt, nabiz_sari_alt, nabiz_sari_ust, nabiz_kirmizi_ust = 45, 55, 100, 130
        solunum_kirmizi_alt, solunum_sari_ust, solunum_kirmizi_ust = 10, 20, 30
        sistolik_kirmizi_alt = 85

    for key, value in hasta.items():
        if value is not None:
            # Kaynak: ESI v4 (Bölüm 5: SpO2 < %92) ve NEWS2 (SpO2 <= %91 skor 3)
            if key == "oksijen":
                if value < 90:
                    kirmizi = True
                    gerekceler.append(f"Oksijen seviyesi kritik (SpO2 %{value})")
                elif 90 <= value < 95:
                    sari = True
                    gerekceler.append(f"Oksijen seviyesi düşük (SpO2 %{value})")

            # Kaynak: ESI v4 Danger Zone Vitals (yaş uyarlamalı) ve NEWS2 (yetişkin <=40 / >=131)
            if key == "nabiz":
                if value < nabiz_kirmizi_alt or value > nabiz_kirmizi_ust:
                    kirmizi = True
                    gerekceler.append(f"Nabız seviyesi kritik ({value} atım/dk)")
                elif (nabiz_kirmizi_alt <= value < nabiz_sari_alt) or (nabiz_sari_ust < value <= nabiz_kirmizi_ust):
                    sari = True
                    gerekceler.append(f"Nabız sınır dışı ({value} atım/dk)")

            # Kaynak: T.C. Sağlık Bakanlığı 31952 Tebliği (hipertansiyon >180 mmHg) ve NEWS2 (hipotansiyon <=90 mmHg)
            if key == "buyuk_tansiyon":
                if value < sistolik_kirmizi_alt or value >= 180:
                    kirmizi = True
                    gerekceler.append(f"Büyük tansiyon kritik ({value} mmHg)")
                elif (sistolik_kirmizi_alt <= value < sistolik_kirmizi_alt + 10) or (150 <= value < 180):
                    sari = True
                    gerekceler.append(f"Büyük tansiyon sınır dışı ({value} mmHg)")

            # Kaynak: T.C. Sağlık Bakanlığı 31952 Tebliği (diyastolik >110 mmHg hipertansif risk)
            if key == "kucuk_tansiyon":
                if value < 50 or value >= 110:
                    kirmizi = True
                    gerekceler.append(f"Küçük tansiyon kritik ({value} mmHg)")
                elif 95 <= value < 110:
                    sari = True
                    gerekceler.append(f"Küçük tansiyon yüksek ({value} mmHg)")

            # Kaynak: ESI v4 (>=38.0 °C ateş), MTS 3. baskı (<35.0 °C hipotermi / >=40.0 °C yüksek ateş) ve NEWS2
            if key == "ates":
                if value < 35.0 or value >= 40.0:
                    kirmizi = True
                    gerekceler.append(f"Vücut sıcaklığı kritik ({value} °C)")
                elif 38.0 <= value < 40.0:
                    sari = True
                    gerekceler.append(f"Yüksek ateş ({value} °C)")

            # Kaynak: ESI v4 Danger Zone Vitals (yaş uyarlamalı) ve NEWS2 (yetişkin <=8 / >=25)
            if key == "solunum_hizi":
                if value < solunum_kirmizi_alt or value > solunum_kirmizi_ust:
                    kirmizi = True
                    gerekceler.append(f"Solunum hızı kritik ({value}/dk)")
                elif solunum_sari_ust < value <= solunum_kirmizi_ust:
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
    panik_notları = []
    metin = turkce_kucult(sikayet)
    travma_kelimeleri = ["bıçak saplan", "bıçaklan", "silah", "bilinç kaybı", "bayıl", "yoğun kanama", "nefes alam", "göğüs ağrısı", "trafik kazası"]
    panik_ifadeleri = ["ölüyorum", "hemen bakın", "acil bakın", "dava açarım", "lütfen", "dayanamıyorum"]
    for travma in travma_kelimeleri:
        if travma in metin and not olumsuz_mu(metin, travma):
            travma_var = True
    for ifade in panik_ifadeleri:
        if ifade in metin:
            panik_notları.append(ifade)
            metin = metin.replace(ifade, "")
    return travma_var, metin.strip(), panik_notları

def turkce_kucult(metin):
    return metin.replace("İ","i").replace("I","ı").lower()

def olumsuz_mu(metin, kelime):
    if kelime not in metin:
        return False
    sonrasi = " ".join(metin.split(kelime)[1].split(",")[0].split()[:3])
    for olumsuz in ["yok", "değil", "olmadı", "bulunmuyor", "değilim"]:
        if olumsuz in sonrasi:
            return True
    return False