# Acil Servis Klinik Karar Destek ve Ön Triyaj Portalı

## Geliştirme Notu

Projenin mimarisi, Streamlit arayüzü, `st.session_state` oturum akışı ve hekim onay/revize süreci (`app.py`), kural motoru (`rules.py`), protokol arama algoritması (`knowledge_base.py`) ve Gemini API entegrasyonu (`agent.py`) tarafımdan geliştirilmiştir.

Geliştirme sürecinde yalnızca şu destekleyici kısımlarda yapay zekâ mentorluğundan yararlanılmıştır:
- 31952 sayılı Resmî Gazete Tebliği'ne dayalı 17 klinik protokol metninin yapılandırılması (`knowledge_base.py`),
- Hata ayıklama rehberliği ve "Açıklama" sekmesi metin düzenlemesi,
- GitHub paketleme dosyalarının (`README.md`, `requirements.txt`, `.gitignore`, `.env.example`) ve ortam değişkeniyle API anahtarı gizleme yapısının hazırlanması.

Acil servislere başvuran hastaların demografik bilgilerini, yaşamsal (vital) bulgularını ve serbest metin şikâyetlerini hibrit bir **Kural Motoru + Klinik Protokol Tabanı (RAG) + Yapılandırılmış Ön Analiz** mimarisiyle değerlendiren ve tüm kararları sorumlu hekimin onayına sunan Streamlit tabanlı Klinik Karar Destek Sistemi prototipidir.

> **Önemli Uyarı:** Bu yazılım yalnızca akademik/eğitim amaçlı bir **klinik karar destek prototipidir**. Kesin tıbbi tanı koymaz ve hekim kararının yerine geçmez. Geliştirme ve test süreçlerinde gerçek hasta verisi kullanılmamaktadır.

---

## Sistem Mimarisi (5 Katman)

1. **Veri Giriş Katmanı (`app.py` — Hasta Girişi):**
   - Hasta demografik bilgileri (ad, yaş, cinsiyet, kronik hastalıklar), opsiyonel 6 vital ölçüm (ateş, SpO₂, nabız, büyük/küçük tansiyon, solunum hızı) ve serbest metin şikâyet girişi.
   - `st.session_state` ile oturum içi veri sürekliliği.
2. **Güvenlik ve Deterministik Kural Motoru (`rules.py`):**
   - *T.C. Sağlık Bakanlığı Renk Kodlu Triyaj Düzenlemesi (13.09.2022, Sayı: 31952)* ile uluslararası *ESI* ve *MTS* eşiklerine göre kritik vital bulguların sıfır toleransla yakalanması (`SpO₂ < %90`, aşırı tansiyon/nabız/ateş/solunum).
   - Açık travma anahtar kelimelerinin doğrudan **Kırmızı Alan** olarak işaretlenmesi.
   - Şikâyet metnindeki panik/duygu ifadelerinin ön işleme süzgecinden geçirilerek nesnel metnin ayrıştırılması.
3. **Klinik Protokol Bilgi Deposu / RAG (`knowledge_base.py`):**
   - 31952 sayılı Resmî Gazete Tebliği ve ESI/MTS kriterlerinden yapılandırılmış 17 klinik protokol maddesi.
   - Anahtar kelime puanlama motoru ile başvuruya en uygun resmi kılavuz maddesinin bulunması ve hekim ekranında şeffaf biçimde kaynak gösterilmesi.
4. **Yapılandırılmış Ön Analiz Katmanı (`agent.py`):**
   - Panikten arındırılmış nesnel şikâyeti ve eşleşen resmi protokolü işleyerek yapısal semptomlar, etkilenen bölge, önerilen branş ve hekim ön özeti üretir.
   - Hibrit güvenlik ilkesi: Kural motorunun ürettiği **Kırmızı Alan** kararı hiçbir koşulda düşürülmez.
   - Ağ veya API kesintilerinde yerel yedek değerlendirme ile kesintisiz çalışır.
5. **Hekim Onay Paneli (`app.py` — Doktor Paneli):**
   - Parola korumalı hekim girişi *(demo şifresi: `doktor1234`)*.
   - Hastaların **Kırmızı → Sarı → Yeşil** öncelik sırasına göre listelenmesi.
   - Hekime önerilen kodu **Onaylama** veya **Revize Etme** yetkisi ve zaman damgalı kayıt tutma.

---

## Proje Yapısı

```text
├── app.py                # Streamlit arayüzü (Hasta Girişi, Doktor Paneli, Açıklama)
├── rules.py              # Vital kural motoru, travma yakalayıcı ve panik ön işleme süzgeci
├── knowledge_base.py     # 31952 sayılı Tebliğ + ESI/MTS klinik protokol deposu ve arama motoru
├── agent.py              # Yapılandırılmış ön analiz motoru ve çevrimdışı yedekleme
├── requirements.txt      # Python bağımlılıkları
├── .env.example          # API anahtarı yapılandırma şablonu
├── .gitignore            # Gizli anahtar ve önbellek dışlama kuralları
└── .streamlit/
    └── config.toml       # Arayüz tema ayarları
```

---

## Kurulum ve Çalıştırma

1. **Bağımlılıkları yükleyin:**
   ```bash
   pip install -r requirements.txt
   ```

2. **API anahtarını ayarlayın:**
   - `.env.example` dosyasının kopyasını `.env` adıyla oluşturun.
   - İçine kendi Gemini API anahtarınızı yazın:
     ```env
     GEMINI_API_KEY=your_api_key_here
     ```
   *(Not: API anahtarı girilmeden de yerel kural motoru ve çevrimdışı yedekleme moduyla uygulama sorunsuz çalışır.)*

3. **Uygulamayı başlatın:**
   ```bash
   streamlit run app.py
   ```

---

## Temel Klinik Referanslar

- T.C. Sağlık Bakanlığı. (2022). *Yataklı Sağlık Tesislerinde Acil Servis Hizmetlerinin Uygulama Usul ve Esasları Hakkında Tebliğ*. Resmî Gazete (Tarih: 13 Eylül 2022, Sayı: 31952).
- Gilboy, N., Tanabe, P., Travers, D., & Rosenau, A. M. (2012). *Emergency Severity Index (ESI): A Triage Tool for Emergency Department Care (Version 4)*. AHRQ.
- Mackway-Jones, K., Marsden, J., & Windle, J. (2013). *Emergency Triage: Manchester Triage Group (3rd ed.)*. Wiley-Blackwell.
