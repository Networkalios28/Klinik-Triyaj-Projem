import streamlit as st
from rules import vital_kontrol, travma_panik_suzgeci
from agent import sikayet_analiz
from knowledge_base import protokol_ara
from database import tablo_olustur, hasta_ekle

st.set_page_config(page_title="Klinik Triyaj Portalı", layout="wide")
tablo_olustur()

col1, col2 = st.columns(2)

with col1:
    st.subheader("Triyaj Personeli Girişi — Lütfen formu doldurunuz.")
    isim = st.text_input("İsminiz:", placeholder="Örn: Ahmet Yılmaz")
    yas = st.number_input("Yaş:", min_value=1, max_value=150, value=20, step=1)
    cinsiyet = st.selectbox("Cinsiyet:", ["Erkek", "Kadın"])
    kronik_hastalık = st.text_input("Bir Kronik Hastalığınız Varsa Yazınız:", placeholder="Örn: Diyabet, Kalp Rahatsızlığı", value=None)
    sikayet = st.text_area("Şikayetiniz:", placeholder="Örn: Karnım ağrıyor")

with col2:
    vital_varmı = st.checkbox("Vital ölçümünüz var mı?", value=False)
    ates = None
    oksijen = None
    nabiz = None
    buyuk_tansiyon = None
    kucuk_tansiyon = None
    solunum_hizi = None
    if vital_varmı:
        col2_1, col2_2 = st.columns(2)
        with col2_1:
            ates = st.number_input("Ateşiniz:", min_value=30.0, max_value=42.0, value=None, step=0.1)
            oksijen = st.number_input("SpO2 %", min_value=50, max_value=100, value=None, step=1)
            nabiz = st.number_input("Nabız (atım/dk)", min_value=30, max_value=220, value=None, step=1)
        with col2_2:
            buyuk_tansiyon = st.number_input("Büyük Tansiyon:", min_value=50, max_value=260, value=None, step=1)
            kucuk_tansiyon = st.number_input("Küçük Tansiyon:", min_value=30, max_value=220, value=None, step=1)
            solunum_hizi = st.number_input("Solunum Hızı (solunum/dk)", min_value=5, max_value=60, value=None, step=1)

if isim.strip() == "" or sikayet.strip() == "":
    if st.button("Gönder", type="primary", use_container_width=True):
        st.warning("Form Doldurulmadı!")
else:
    if st.button("Gönder", type="primary", use_container_width=True):
        hasta = {
            "yas": yas,
            "ates": ates,
            "oksijen": oksijen,
            "nabiz": nabiz,
            "buyuk_tansiyon": buyuk_tansiyon,
            "kucuk_tansiyon": kucuk_tansiyon,
            "solunum_hizi": solunum_hizi
        }
        aciliyet, gerekceler = vital_kontrol(hasta)
        travma, temiz, panik_notlari = travma_panik_suzgeci(sikayet)
        protokol = protokol_ara(temiz)
        with st.spinner("Triyaj Değerlendirmesi Yapılıyor..."):
            sonuc = sikayet_analiz(temiz, yas, kronik_hastalık, protokol)
        if travma:
            aciliyet = "Kırmızı"
            gerekceler.append("Açık Travmalı Hasta")
        oncelik = {"Yeşil": 1, "Sarı": 2, "Kırmızı": 3}
        if protokol is not None:
            if oncelik.get(protokol["aciliyet"], 1) > oncelik.get(aciliyet, 1):
                aciliyet = protokol["aciliyet"]
                gerekceler.append(f"Protokol Eşleşmesi: {protokol['baslik']}")
        if oncelik.get(sonuc["aciliyet"], 1) > oncelik.get(aciliyet, 1):
            aciliyet = sonuc["aciliyet"]
        if protokol is not None:
            kilavuz_bilgisi = f"Proje Protokolü {protokol['kod']} — {protokol['baslik']} (Kaynak: {protokol['kaynak']})"
        else:
            kilavuz_bilgisi = None
        hasta_ekle({
            "isim": isim,
            "yas": yas,
            "cinsiyet": cinsiyet,
            "kronik_hastalik": kronik_hastalık,
            "sikayet": temiz,
            "ilk_aciliyet": aciliyet,
            "aciliyet": aciliyet,
            "gerekceler": gerekceler,
            "semptomlar": sonuc["semptomlar"],
            "etkilenen_bolge": sonuc["etkilenen_bolge"],
            "brans": sonuc["brans"],
            "on_ozet": sonuc["on_ozet"],
            "kilavuz_bilgisi": kilavuz_bilgisi,
            "panik_notlari": panik_notlari,
            "onay_durumu": "Onay Bekliyor",
            "onay_zamani": None,
            "hekim_notu": ""
        })
        st.success("Kaydınız Alındı!")
