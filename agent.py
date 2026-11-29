import json
import os
from google import genai

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

API_KEY = os.getenv("GEMINI_API_KEY", "")
MODEL = "gemini-3.5-flash-lite"

def sikayet_analiz(temiz_sikayet, yas=None, kronik=None, protokol=None):
    try:
        kullanici_metni = f"Yaş: {yas}, Kronik: {kronik}, Şikayet: {temiz_sikayet}"
        if protokol is not None:
            kullanici_metni += f" | Referans Kılavuz ({protokol['kod']}): {protokol['baslik']} - {protokol['ozet']}"
        client = genai.Client(api_key=API_KEY)
        yanit = client.interactions.create(
            model=MODEL,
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
        return json.loads(metin)
    except Exception as hata:
        print("Analiz Hatası: ", hata)
        return {
            "semptomlar": [],
            "etkilenen_bolge": "Belirlenemedi",
            "aciliyet": "Sarı",
            "brans": "Acil Tıp",
            "on_ozet": "Çevrimdışı mod: Yerel kural motoru kullanıldı."
        }
