import os
import rules
import knowledge_base as kb
import agent
import database


def cevrimdisi_degerlendir(sikayet, yas=30, vitaller=None):
    if vitaller is None:
        vitaller = {}
    vital_sozluk = {"yas": yas}
    vital_sozluk.update(vitaller)

    aciliyet, gerekceler = rules.vital_kontrol(vital_sozluk)
    travma, temiz, panik_notlari = rules.travma_panik_suzgeci(sikayet)
    protokol = kb.protokol_ara(temiz)

    eski_anahtar = agent.API_KEY
    agent.API_KEY = ""
    sonuc = agent.sikayet_analiz(temiz, yas, None, protokol)
    agent.API_KEY = eski_anahtar

    if travma:
        aciliyet = "Kırmızı"
    oncelik = {"Yeşil": 1, "Sarı": 2, "Kırmızı": 3}
    if protokol is not None and oncelik.get(protokol["aciliyet"], 1) > oncelik.get(aciliyet, 1):
        aciliyet = protokol["aciliyet"]
    if oncelik.get(sonuc["aciliyet"], 1) > oncelik.get(aciliyet, 1):
        aciliyet = sonuc["aciliyet"]
    return aciliyet, protokol, panik_notlari


def testleri_calistir():
    # 1. Çevrimdışı kritik kırmızı vakalar
    kirmizi_ornekler = [
        "Göğsüm sıkışıyor, ağrı sol koluma vuruyor",
        "Annem konuşamıyor, yüzü kaydı, sağ kolunu kaldıramıyor",
        "Arı soktu, dilim ve boğazım şişiyor",
        "Nefesim daralıyor, dudaklarım morardı",
        "Oğlum çamaşır suyu içti",
        "Babam nefes alamıyor",
    ]
    for cumle in kirmizi_ornekler:
        kod, _, _ = cevrimdisi_degerlendir(cumle)
        assert kod == "Kırmızı", f"HATA: '{cumle}' için Kırmızı bekleniyordu, {kod} geldi!"

    # 2. Türkçe büyük İ testi
    kod, protokol, _ = cevrimdisi_degerlendir("İntihar etmeyi düşünüyorum")
    assert protokol is not None and protokol["kod"] == "S07", "HATA: İntihar protokolü (S07) eşleşmedi!"
    assert kod == "Sarı", f"HATA: S07 için Sarı bekleniyordu, {kod} geldi!"

    # 3. Olumsuzlama ve hafif kesik testleri (Kırmızı olmamalı!)
    kod_olumsuz, _, _ = cevrimdisi_degerlendir("Göğüs ağrısı yok, sadece hafif öksürük")
    assert kod_olumsuz == "Yeşil", f"HATA: Olumsuzlama Yeşil olmalıydı, {kod_olumsuz} geldi!"

    kod_kesik, _, _ = cevrimdisi_degerlendir("Bıçakla parmağımı hafif kestim")
    assert kod_kesik != "Kırmızı", f"HATA: Hafif kesik Kırmızı olmamalıydı, {kod_kesik} geldi!"

    # 4. Panik ifadelerinin hekime saklanması
    _, _, panik = cevrimdisi_degerlendir("Ölüyorum dayanamıyorum karnım çok ağrıyor")
    assert "ölüyorum" in panik and "dayanamıyorum" in panik, "HATA: Panik notları saklanmadı!"

    # 5. Vital sınır değerleri ve pediatrik yaş uyarlaması
    assert rules.vital_kontrol({"yas": 25, "ates": 39.95})[0] == "Sarı", "HATA: 39.95 °C Sarı olmalı!"
    assert rules.vital_kontrol({"yas": 25, "ates": 40.0})[0] == "Kırmızı", "HATA: 40.0 °C Kırmızı olmalı!"
    assert rules.vital_kontrol({"yas": 1, "nabiz": 150})[0] == "Yeşil", "HATA: 1 yaş nabız 150 normal olmalı!"
    assert rules.vital_kontrol({"yas": 30, "nabiz": 150})[0] == "Kırmızı", "HATA: Yetişkin nabız 150 Kırmızı olmalı!"

    # 6. SQLite kalıcı kayıt ve revizyonda eski kodun korunması
    eski_db = database.DB_DOSYASI
    database.DB_DOSYASI = "test_birim.db"
    if os.path.exists("test_birim.db"):
        os.remove("test_birim.db")
    try:
        database.tablo_olustur()
        database.hasta_ekle({
            "isim": "Birim Test", "yas": 40, "cinsiyet": "Erkek",
            "kronik_hastalik": None, "sikayet": "göğüs sıkışması",
            "ilk_aciliyet": "Kırmızı", "aciliyet": "Kırmızı",
            "gerekceler": ["Protokol"], "semptomlar": [],
            "etkilenen_bolge": "Göğüs", "brans": "Kardiyoloji",
            "on_ozet": "Test", "kilavuz_bilgisi": "Proje Protokolü K01",
            "panik_notlari": [], "onay_durumu": "Onay Bekliyor",
            "onay_zamani": None, "hekim_notu": ""
        })
        kayitlar = database.hastalari_getir()
        assert len(kayitlar) == 1
        database.hasta_guncelle(kayitlar[0]["id"], "Sarı", "Revize Edildi", "08.12.2026 23:25", "EKG normal")
        guncel = database.hastalari_getir()
        assert guncel[0]["ilk_aciliyet"] == "Kırmızı"
        assert guncel[0]["aciliyet"] == "Sarı"
        assert guncel[0]["hekim_notu"] == "EKG normal"
    finally:
        database.DB_DOSYASI = eski_db
        if os.path.exists("test_birim.db"):
            os.remove("test_birim.db")

    print("TÜM BİRİM TESTLERİ BAŞARIYLA GEÇTİ! (13/13)")


if __name__ == "__main__":
    testleri_calistir()
