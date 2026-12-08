import json
import os
from google import genai

if os.path.exists(".env"):
    with open(".env", "r", encoding="utf-8") as dosya:
        for satir in dosya:
            satir = satir.strip()
            if satir and not satir.startswith("#") and "=" in satir:
                anahtar, deger = satir.split("=", 1)
                os.environ.setdefault(anahtar.strip(), deger.strip())

API_KEY = os.getenv("GEMINI_API_KEY", "")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")


def gizli_deger_al(anahtar, varsayilan=""):
    deger = os.getenv(anahtar, "")
    if deger:
        return deger
    try:
        import streamlit as st
        return str(st.secrets.get(anahtar, varsayilan))
    except Exception:
        return varsayilan


def sikayet_analiz(temiz_sikayet, yas=None, kronik=None, protokol=None):
    try:
        aktif_anahtar = API_KEY if API_KEY else gizli_deger_al("GEMINI_API_KEY", "")
        aktif_model = gizli_deger_al("GEMINI_MODEL", MODEL)
        kullanici_metni = f"Yaş: {yas}, Kronik: {kronik}, Şikayet: {temiz_sikayet}"
        if protokol is not None:
            kullanici_metni += f" | Proje Protokolü {protokol['kod']} ({protokol['kaynak']}): {protokol['baslik']} - {protokol['ozet']}"
        client = genai.Client(api_key=aktif_anahtar)
        yanit = client.interactions.create(
            model=aktif_model,
            system_instruction = """
                Sen bir Acil Servis Klinik Karar Destek ön triyaj motorusun.
                T.C. Sağlık Bakanlığı renk kodlu triyaj düzenlemesine göre ön değerlendirme yap.
                Kesin tanı koyma. Yanıtında 'yapay zeka', 'AI' veya 'LLM' gibi ifadeler kullanma.
                Girdide bir 'Referans Kılavuz' verildiyse değerlendirmeni öncelikle o kılavuz maddesine dayandır ve ön özette kılavuz koduna (örn. SB-31952-S01) atıfta bulun.
                Yanıtını SADECE geçerli saf JSON olarak ver; başında/sonunda açıklama veya ``` işareti olmasın!
                Tam olarak şu 5 anahtarı kullan:
                {
                    "semptomlar": ["semptom1", "semptom2"],
                    "etkilenen_bolge": "ör. Karın",
                    "aciliyet": "Kırmızı veya Sarı veya Yeşil",
                    "brans": "ör. Dahiliye",
                    "on_ozet": "Hekim için 1-2 cümlelik nesnel klinik özet"
                }
                """,
                input=kullanici_metni
        )
        metin = yanit.output_text.strip().replace("```json", "").replace("```", "").strip()
        sonuc = json.loads(metin)
        ham = str(sonuc.get("aciliyet", "")).replace("İ", "i").replace("I", "ı").lower()
        if "kırmızı" in ham or "kirmizi" in ham:
            sonuc["aciliyet"] = "Kırmızı"
        elif "sarı" in ham or "sari" in ham:
            sonuc["aciliyet"] = "Sarı"
        elif "yeşil" in ham or "yesil" in ham:
            sonuc["aciliyet"] = "Yeşil"
        else:
            sonuc["aciliyet"] = "Sarı"
            sonuc["on_ozet"] = sonuc.get("on_ozet", "") + " (Uyarı: Model aciliyet çıktısı doğrulanamadı, hekim kontrolü gereklidir.)"
        return sonuc

    except Exception as hata:
        print("Analiz Hatası: ", hata)
        if protokol is not None:
            return {
                "semptomlar": [],
                "etkilenen_bolge": protokol["baslik"],
                "aciliyet": protokol["aciliyet"],
                "brans": protokol["brans"],
                "on_ozet": f"Çevrimdışı mod ({protokol['kod']}): {protokol['ozet']}"
            }
        else:
            return {
                "semptomlar": [],
                "etkilenen_bolge": "Belirlenemedi",
                "aciliyet": "Sarı",
                "brans": "Acil Tıp",
                "on_ozet": "Çevrimdışı mod: Şikâyet değerlendirilemedi, hekim değerlendirmesi gereklidir."
            }
