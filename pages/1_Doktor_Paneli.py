import hashlib
import os
from datetime import datetime
import streamlit as st
from database import tablo_olustur, hastalari_getir, hasta_guncelle

if os.path.exists(".env"):
    with open(".env", "r", encoding="utf-8") as dosya:
        for satir in dosya:
            satir = satir.strip()
            if satir and not satir.startswith("#") and "=" in satir:
                anahtar, deger = satir.split("=", 1)
                os.environ.setdefault(anahtar.strip(), deger.strip())

st.set_page_config(page_title="Doktor Paneli", layout="wide")
tablo_olustur()

if "hekim_giris" not in st.session_state:
    st.session_state["hekim_giris"] = False

def sifre_hashle(metin):
    return hashlib.sha256(metin.encode("utf-8")).hexdigest()

HEKIM_PAROLA_HASH = os.getenv("HEKIM_PAROLA_HASH", "")
if HEKIM_PAROLA_HASH == "":
    try:
        HEKIM_PAROLA_HASH = str(st.secrets.get("HEKIM_PAROLA_HASH", ""))
    except Exception:
        HEKIM_PAROLA_HASH = ""

if not st.session_state["hekim_giris"]:
    if HEKIM_PAROLA_HASH == "":
        st.warning("HEKIM_PAROLA_HASH ortam değişkeni ayarlanmamış!")
    else:
        kod = st.text_input("Hekim Kodu:", type="password", width=130)
        if st.button("Giriş", type="primary", width=130):
            if sifre_hashle(kod) == HEKIM_PAROLA_HASH:
                st.session_state["hekim_giris"] = True
                st.rerun()
            else:
                st.warning("Yanlış Kod!")
else:
    col_sol, col_sag = st.columns([8, 1])
    with col_sag:
        if st.button("Çıkış", type="primary"):
            st.session_state["hekim_giris"] = False
            st.rerun()
    with col_sol:
        st.subheader("Hastalar")

        etiketler = {
            "id": "Kayıt No",
            "isim": "Ad Soyad",
            "yas": "Yaş",
            "cinsiyet": "Cinsiyet",
            "kronik_hastalik": "Kronik Hastalık",
            "sikayet": "Şikâyet",
            "ilk_aciliyet": "İlk Ön Triyaj Kodu",
            "aciliyet": "Güncel Triyaj Kodu",
            "gerekceler": "Kural Motoru Gerekçeleri",
            "semptomlar": "Tespit Edilen Semptomlar",
            "etkilenen_bolge": "Etkilenen Bölge",
            "brans": "Önerilen Branş",
            "on_ozet": "Klinik Ön Özet",
            "kilavuz_bilgisi": "Protokol Referansı (Proje İçi Kod)",
            "panik_notlari": "Hasta İfade / Ağrı Tonu Notu",
            "onay_durumu": "Durum",
            "onay_zamani": "Onay Zamanı",
            "hekim_notu": "Hekim Notu"
        }

        hastalar = hastalari_getir()
        sira = {"Kırmızı": 1, "Sarı": 2, "Yeşil": 3}

        def oncelik_getir(hasta):
            return sira.get(hasta["aciliyet"], 3)

        sirali_hastalar = sorted(hastalar, key=oncelik_getir)

        for i, hasta in enumerate(sirali_hastalar):
            with st.expander(f"**ACİLİYET**: {hasta['aciliyet']} | **Hasta**: {hasta['isim']} | **Onay Durumu**: {hasta['onay_durumu']}"):
                for anahtar, deger in hasta.items():
                    if deger is None or deger == "" or deger == []:
                        pass
                    else:
                        baslik = etiketler.get(anahtar, anahtar)
                        if isinstance(deger, list):
                            deger = ", ".join(deger)
                        st.write(f"**{baslik}:** {deger}")

                if hasta["onay_durumu"] == "Onay Bekliyor":
                    secenekler = ["Kırmızı", "Sarı", "Yeşil"]
                    yeni_aciliyet = st.selectbox("Kodu Revize Et", secenekler, index=secenekler.index(hasta["aciliyet"]), width=120, key=f"secim_{hasta['id']}")
                    hekim_notu = st.text_input("Hekim Notu (İsteğe Bağlı):", key=f"not_{hasta['id']}")
                    if st.button("Onayla", type="primary", key=f"onay_{hasta['id']}"):
                        if hasta["aciliyet"] == yeni_aciliyet:
                            onay_durumu = "Onaylandı"
                        else:
                            onay_durumu = "Revize Edildi"
                        onay_zamani = datetime.now().strftime("%d.%m.%Y %H:%M")
                        hasta_guncelle(hasta["id"], yeni_aciliyet, onay_durumu, onay_zamani, hekim_notu)
                        st.rerun()
                else:
                    if hasta["onay_durumu"] == "Revize Edildi":
                        st.success(f"Revize Edildi ({hasta['ilk_aciliyet']} → {hasta['aciliyet']}) — {hasta['onay_zamani']}")
                    else:
                        st.success(f"{hasta['onay_durumu']} — {hasta['onay_zamani']}")
