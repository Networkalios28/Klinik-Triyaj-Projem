# Acil Servis Klinik Karar Destek ve Ön Triyaj Portalı

**Canlı Demo (Streamlit Cloud):** [https://klinik-triyaj-projem.streamlit.app](https://klinik-triyaj-projem.streamlit.app/)

## Geliştirme Notu

Bu proje benim tarafımdan tasarlanmış ve temel yazılım bileşenleri sıfırdan geliştirilmiştir. Tarafımdan geliştirilen ana bileşenler:
- **Sistem Mimarisi ve Literatür Temeli:** 5 katmanlı hibrit klinik karar destek mimarisinin kurgulanması ve literatür bulgularının (panik süzgeci, hibrit güvenlik ilkesi, hekim denetimi) koda aktarılması,
- **Arayüz ve Çok Sayfalı İş Akışı (`app.py`, `pages/`):** Triyaj personeli giriş ekranı, opsiyonel vital ölçüm formu, öncelik sıralı (Kırmızı → Sarı → Yeşil) hekim onay/revize akışı ve zaman damgalı kayıt yapısı,
- **Kural Motoru ve Metin Ön İşleme (`rules.py`):** 6 vital parametrenin `None` güvenli eşik denetimi, Türkçe küçük harf dönüşümü (`İ→i`, `I→ı`), olumsuzlama kontrolü (`yok/değil/olmadı`), açık travma yakalama ve panik/ağrı tonu ayıklama mantığı,
- **Protokol Arama Motoru (`knowledge_base.py`):** Anahtar kelime puanlamasıyla en uygun klinik protokolü bulan `protokol_ara` arama algoritması,
- **Kalıcı Veritabanı (`database.py`):** SQLite (`triyaj.db`) tablo şeması ile hasta ekleme, listeleme ve eski/yeni kod geçmişini koruyan güncelleme (CRUD) fonksiyonları,
- **Dil Modeli Entegrasyonu ve Hibrit Karar (`agent.py`, `app.py`):** Gemini API istemcisi, yapılandırılmış JSON çıkarımı, çıktı doğrulama, çevrimdışı protokol yedeği ve en yüksek risk (`max`) birleştirme kuralı.

Geliştirme ve revizyon sürecinde aşağıdaki destekleyici kısımlarda yapay zekâ mentorluğundan destek alınmıştır:
- 31952 sayılı Tebliğ, ESI v4 ve MTS kaynaklarına dayalı 17 protokol metninin ve kaynak/sayfa referanslarının yapılandırılması (`knowledge_base.py`, `rules.py` eşik kaynak yorumları),
- 50 vakalık sentetik değerlendirme seti (`sentetik_vakalar.json`), birim testleri (`test_triyaj.py`) ve değerlendirme scriptinin (`degerlendirme.py`) oluşturulması,
- SHA-256 parola doğrulama / `.env` okuma bloğu, "Açıklama" sayfası metin düzenlemesi ve GitHub paketleme dosyalarının (`README.md`, `requirements.txt`, `.gitignore`, `.env.example`) hazırlanması.

---

Acil servislere başvuran hastaların demografik bilgilerini, yaşamsal (vital) bulgularını ve serbest metin şikâyetlerini **Deterministik Kural Motoru + Klinik Protokol Tabanı + Yapılandırılmış Ön Analiz** hibrit mimarisiyle değerlendiren ve tüm kararları sorumlu hekimin onayına sunan Streamlit tabanlı Klinik Karar Destek Sistemi prototipidir.

> **Önemli Uyarı:** Bu yazılım yalnızca akademik/eğitim amaçlı bir **klinik karar destek prototipidir**. Kesin tıbbi tanı koymaz ve hekim kararının yerine geçmez. Geliştirme, test ve değerlendirme süreçlerinde gerçek hasta verisi kesinlikle kullanılmamıştır.

---

## Sistem Mimarisi (5 Katman)

1. **Veri Giriş Katmanı (`app.py` — Triyaj Personeli Girişi):**
   - Hasta demografik bilgileri, opsiyonel 6 vital ölçüm (ateş, SpO₂, nabız, büyük/küçük tansiyon, solunum hızı) ve serbest metin şikâyet girişi.
   - Tüm başvurular ortak **SQLite (`triyaj.db`)** veritabanına kalıcı olarak kaydedilir; sayfa yenilense veya farklı cihazdan açılsa da veriler kaybolmaz.
2. **Güvenlik ve Deterministik Kural Motoru (`rules.py`):**
   - *ESI v4 (Bölüm 5 — Danger Zone Vitals)*, *NEWS2*, *MTS* ve *31952 sayılı Tebliğ* eşiklerine göre boşluksuz vital aralıkları ve **pediatrik / yetişkin yaş uyarlaması** (1–2 yaş, 3–8 yaş, >8 yaş).
   - Türkçe karakter uyumlu (`İ→i`, `I→ı`) açık travma yakalama, olumsuzlama kontrolü (`"göğüs ağrısı yok"` gibi ifadelerde yanlış kırmızı alarmı önleme) ve hafif yaralanma ayrımı.
   - Şikâyetteki panik/ağrı tonu ifadelerinin (`"ölüyorum"`, `"dayanamıyorum"`) model girdisinden arındırılırken hekim ekranında ayrı bir alanda korunması.
3. **Klinik Protokol Bilgi Deposu (`knowledge_base.py`):**
   - 31952 sayılı Tebliğ (Madde 8 / EK-1), ESI v4 ve MTS kaynaklarına dayanan 17 proje içi protokol (`K01`–`Y02`).
   - Olumsuzlama duyarlı anahtar kelime ve kök puanlama motoru; eşleşen protokolün aciliyet kodu nihai kararın **en yüksek risk (`max`)** birleştirmesine doğrudan katılır.
4. **Yapılandırılmış Ön Analiz ve Çevrimdışı Yedek (`agent.py`):**
   - Panikten arındırılmış metni ve eşleşen protokolü işleyerek yapısal semptomlar, etkilenen bölge, önerilen branş ve hekim ön özeti üretir; modelin döndürdüğü aciliyet çıktısı doğrulanır.
   - **Hibrit güvenlik ilkesi:** Nihai kod = `max(vital_kodu, travma_kodu, protokol_kodu, model_kodu)`. Dil modeli kural veya protokol kaynaklı Kırmızı kodu asla düşüremez.
   - **Çevrimdışı dayanıklılık:** API/internet kesintisinde eşleşen protokolün kodu kullanılır; eşleşme yoksa durum açıkça *"Şikâyet değerlendirilemedi, hekim değerlendirmesi gereklidir"* olarak işaretlenir.
5. **Hekim Onay Paneli (`pages/1_Doktor_Paneli.py`) ve Kalıcı Kayıt (`database.py`):**
   - Triyaj girişinden ayrı sayfada çalışan, SHA-256 hash ve ortam değişkeni (`HEKIM_PAROLA_HASH`) korumalı hekim ekranı.
   - Kırmızı → Sarı → Yeşil öncelik sıralaması; onay veya revizyon işlemlerinde **ilk kod (`ilk_aciliyet`)**, **güncel kod (`aciliyet`)**, **işlem zamanı** ve **hekim gerekçesi (`hekim_notu`)** birlikte saklanır.

---

## Değerlendirme Sonuçları (50 Sentetik Vaka)

Sistem; 16 Kırmızı, 16 Sarı ve 18 Yeşil vakadan oluşan (çocuk/yetişkin/yaşlı, vitalli/vitalsiz, olumsuzlamalı, panik ifadeli ve günlük konuşma dili vakalarını içeren) `sentetik_vakalar.json` seti üzerinde 3 farklı yapılandırmada test edilmiştir (`python degerlendirme.py --gemini`):

| Yapılandırma | Genel Uyum | Eksik Triyaj | Aşırı Triyaj | Kırmızı Kaçırılan |
| :--- | :---: | :---: | :---: | :---: |
| **Yalnız Kurallar (Vital + Travma)** | 32/50 (%64.0) | 18 (%36.0) | 0 (%0.0) | 8/16 |
| **Çevrimdışı Yedek (Kurallar + Protokol)** | 46/50 (%92.0) | 1 (%2.0) | 3 (%6.0) | 1/16 |
| **Tam Hibrit (Kurallar + Protokol + Gemini)** | 49/50 (%98.0) | 1 (%2.0) | 0 (%0.0) | 0/16 |

Detaylı çıktı ve vaka bazlı farklar `degerlendirme_sonuclari.json` dosyasında yer almaktadır.

---

## Hedeflenen Donanım Entegrasyonu

Bu çalışma mevcut aşamada yazılım prototipi olarak geliştirilmiştir; vital değerler şu an triyaj personeli veya simülasyon amacıyla girilmektedir. Donanım aşamasında Raspberry Pi, MAX30102 (SpO₂/Nabız), MLX90614 (Temassız Ateş), entegre tansiyon manşonu ve 58mm termal fiş yazıcısı içeren aşağıdaki kiosk tasarımıyla verilerin doğrudan sensörlerden alınması hedeflenmektedir:

![Akıllı Klinik Triyaj Kiosku Prototip Tasarımı](assets/kiosk_prototip.jpg)

---

## Proje Yapısı

```text
├── app.py                        # Ana sayfa: Triyaj Personeli Girişi
├── pages/
│   ├── 1_Doktor_Paneli.py        # SHA-256 parola korumalı Hekim Onay ve Revize Paneli
│   └── 2_Açıklama.py             # Sistem özeti, renk kodları ve donanım vizyonu
├── database.py                   # SQLite (triyaj.db) kalıcı kayıt ve revizyon geçmişi
├── rules.py                      # Yaş uyarlamalı vital eşikleri, Türkçe küçültme, olumsuzlama ve panik süzgeci
├── knowledge_base.py             # 17 proje içi klinik protokol (31952 Tebliğ / ESI v4 / MTS) ve arama motoru
├── agent.py                      # Yapılandırılmış Gemini ön analizi, çıktı doğrulama ve çevrimdışı yedek
├── test_triyaj.py                # 13 maddelik otomatik birim testleri
├── degerlendirme.py              # 3 yapılandırmalı sentetik değerlendirme scripti
├── sentetik_vakalar.json         # 50 maddelik gerekçeli sentetik vaka seti
├── degerlendirme_sonuclari.json  # Çalıştırılmış değerlendirme sonuçları
├── assets/
│   └── kiosk_prototip.jpg        # Hedeflenen donanım prototip paftası
├── .streamlit/
│   └── config.toml               # Arayüz tema ayarları
├── requirements.txt              # Python bağımlılıkları
├── .env.example                  # Ortam değişkenleri yapılandırma şablonu
└── .gitignore                    # Gizli anahtar, yerel veritabanı ve önbellek dışlama kuralları
```

---

## Kurulum ve Çalıştırma

1. **Bağımlılıkları yükleyin (Python 3.10+):**
   ```bash
   pip install -r requirements.txt
   ```

2. **Ortam değişkenlerini (`.env`) ayarlayın:**
   - `.env.example` dosyasını `.env` adıyla kopyalayın.
   - Hekim Paneli girişi için kendi belirlediğiniz bir parolanın SHA-256 hash değerini üretip `HEKIM_PAROLA_HASH` alanına yazın:
     ```bash
     python -c "import hashlib; print(hashlib.sha256('PAROLANIZ'.encode()).hexdigest())"
     ```
   - Canlı dil modeli analizi için `GEMINI_API_KEY` değerini ekleyin *(boş bırakılırsa uygulama çevrimdışı protokol yedeğiyle çalışmaya devam eder)*.

3. **Uygulamayı başlatın:**
   ```bash
   streamlit run app.py
   ```

4. **Birim testlerini ve sentetik değerlendirmeyi çalıştırın:**
   ```bash
   python test_triyaj.py
   python degerlendirme.py
   # Canlı Gemini dahil 3 mod karşılaştırması için (.env içinde GEMINI_API_KEY gerekir):
   python degerlendirme.py --gemini
   ```

---

## Temel Klinik Referanslar

- T.C. Sağlık Bakanlığı. (2022). *Yataklı Sağlık Tesislerinde Acil Servis Hizmetlerinin Uygulama Usul ve Esasları Hakkında Tebliğ*. Resmî Gazete (Tarih: 13 Eylül 2022, Sayı: 31952), Madde 8 ve EK-1.
- Gilboy, N., Tanabe, P., Travers, D., & Rosenau, A. M. (2012). *Emergency Severity Index (ESI): A Triage Tool for Emergency Department Care (Version 4, Implementation Handbook)*. AHRQ Publication No. 12-0014.
- Mackway-Jones, K., Marsden, J., & Windle, J. (Eds.). (2013). *Emergency Triage: Manchester Triage Group (3rd ed.)*. Wiley-Blackwell.
- Royal College of Physicians. (2017). *National Early Warning Score (NEWS) 2: Standardising the assessment of acute-illness severity in the NHS*.
