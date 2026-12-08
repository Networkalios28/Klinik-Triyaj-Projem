import json
import sys
import rules
import knowledge_base as kb
import agent

ONCELIK = {"Yeşil": 1, "Sarı": 2, "Kırmızı": 3}


def mod_yalniz_kurallar(vaka):
    vital = {"yas": vaka["yas"]}
    vital.update(vaka["vitaller"])
    aciliyet, _ = rules.vital_kontrol(vital)
    travma, _, _ = rules.travma_panik_suzgeci(vaka["sikayet"])
    if travma:
        aciliyet = "Kırmızı"
    return aciliyet


def mod_cevrimdisi_yedek(vaka):
    aciliyet = mod_yalniz_kurallar(vaka)
    _, temiz, _ = rules.travma_panik_suzgeci(vaka["sikayet"])
    protokol = kb.protokol_ara(temiz)

    eski_anahtar = agent.API_KEY
    agent.API_KEY = ""
    sonuc = agent.sikayet_analiz(temiz, vaka["yas"], vaka["kronik_hastalik"], protokol)
    agent.API_KEY = eski_anahtar

    if protokol is not None and ONCELIK.get(protokol["aciliyet"], 1) > ONCELIK.get(aciliyet, 1):
        aciliyet = protokol["aciliyet"]
    if ONCELIK.get(sonuc["aciliyet"], 1) > ONCELIK.get(aciliyet, 1):
        aciliyet = sonuc["aciliyet"]
    return aciliyet


def mod_hibrit_gemini(vaka):
    aciliyet = mod_yalniz_kurallar(vaka)
    _, temiz, _ = rules.travma_panik_suzgeci(vaka["sikayet"])
    protokol = kb.protokol_ara(temiz)
    sonuc = agent.sikayet_analiz(temiz, vaka["yas"], vaka["kronik_hastalik"], protokol)

    if protokol is not None and ONCELIK.get(protokol["aciliyet"], 1) > ONCELIK.get(aciliyet, 1):
        aciliyet = protokol["aciliyet"]
    if ONCELIK.get(sonuc["aciliyet"], 1) > ONCELIK.get(aciliyet, 1):
        aciliyet = sonuc["aciliyet"]
    return aciliyet


def olc(vakalar, fonksiyon):
    toplam = len(vakalar)
    uyum = 0
    eksik_triyaj = 0
    asiri_triyaj = 0
    kirmizi_toplam = 0
    kirmizi_kacan = 0
    hatalar = []

    for vaka in vakalar:
        tahmin = fonksiyon(vaka)
        referans = vaka["referans_kod"]

        if referans == "Kırmızı":
            kirmizi_toplam += 1

        if tahmin == referans:
            uyum += 1
        elif ONCELIK[tahmin] < ONCELIK[referans]:
            eksik_triyaj += 1
            if referans == "Kırmızı":
                kirmizi_kacan += 1
            hatalar.append(f"{vaka['id']} (Eksik: {referans} -> {tahmin})")
        else:
            asiri_triyaj += 1
            hatalar.append(f"{vaka['id']} (Aşırı: {referans} -> {tahmin})")

    return {
        "toplam": toplam,
        "uyum_sayisi": uyum,
        "uyum_yuzde": round(100 * uyum / toplam, 1),
        "eksik_sayisi": eksik_triyaj,
        "eksik_yuzde": round(100 * eksik_triyaj / toplam, 1),
        "asiri_sayisi": asiri_triyaj,
        "asiri_yuzde": round(100 * asiri_triyaj / toplam, 1),
        "kirmizi_kacan": kirmizi_kacan,
        "kirmizi_toplam": kirmizi_toplam,
        "hatalar": hatalar
    }


def main():
    with open("sentetik_vakalar.json", "r", encoding="utf-8") as f:
        vakalar = json.load(f)

    gemini_dahil = "--gemini" in sys.argv
    sonuclar = {}

    sonuclar["Yalnız Kurallar (Vital + Travma)"] = olc(vakalar, mod_yalniz_kurallar)
    sonuclar["Çevrimdışı Yedek (Kurallar + Protokol)"] = olc(vakalar, mod_cevrimdisi_yedek)

    if gemini_dahil:
        print(f"Gemini hibrit değerlendirmesi çalıştırılıyor ({len(vakalar)} vaka)...")
        sonuclar["Tam Hibrit (Kurallar + Protokol + Gemini)"] = olc(vakalar, mod_hibrit_gemini)

    print("\n| Yapılandırma | Genel Uyum | Eksik Triyaj | Aşırı Triyaj | Kırmızı Kaçırılan |")
    print("| :--- | :---: | :---: | :---: | :---: |")
    for ad, r in sonuclar.items():
        print(
            f"| {ad} | {r['uyum_sayisi']}/{r['toplam']} (%{r['uyum_yuzde']}) "
            f"| {r['eksik_sayisi']} (%{r['eksik_yuzde']}) "
            f"| {r['asiri_sayisi']} (%{r['asiri_yuzde']}) "
            f"| {r['kirmizi_kacan']}/{r['kirmizi_toplam']} |"
        )

    for ad, r in sonuclar.items():
        if r["hatalar"]:
            print(f"\n[{ad}] Farklı çıkan vakalar:", ", ".join(r["hatalar"]))

    with open("degerlendirme_sonuclari.json", "w", encoding="utf-8") as f:
        json.dump(sonuclar, f, ensure_ascii=False, indent=2)
    print("\nDetaylı sonuçlar 'degerlendirme_sonuclari.json' dosyasına kaydedildi.")


if __name__ == "__main__":
    main()
