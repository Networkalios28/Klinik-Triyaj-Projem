import streamlit as st
from rules import vital_kontrol, travma_panik_suzgeci
from agent import sikayet_analiz
from knowledge_base import protokol_ara
from datetime import datetime

st.set_page_config(page_title="Klinik Triyaj Portalı",layout="wide")
if "hekim_giris" not in st.session_state:
    st.session_state["hekim_giris"] = False
    st.session_state["hastalar"] = []

tab1, tab2, tab3 = st.tabs(["Hasta Girişi", "Doktor Paneli","Açıklama"])

with tab1:
    col1,col2 = st.columns(2)

    with col1:
        st.subheader("Hoş geldiniz lütfen formu doldurunuz.")
        isim = st.text_input("İsminiz:",  placeholder="Örn: Ahmet Yılmaz")
        yas = st.number_input("Yaş:", min_value=1, max_value=150, value=20, step=1)
        cinsiyet = st.selectbox("Cinsiyet:", ["Erkek", "Kadın"])
        kronik_hastalık = st.text_input("Bir Kronik Hastalığınız Varsa Yazınız:",  placeholder="Örn: Diyabet, Kalp Rahatsızlığı", value=None)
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
                oksijen = st.number_input("SpO2 %", min_value=75, max_value=100, value=None, step=1)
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
                "ates":ates,
                "oksijen":oksijen,
                "nabiz":nabiz,
                "buyuk_tansiyon":buyuk_tansiyon,
                "kucuk_tansiyon":kucuk_tansiyon,
                "solunum_hizi":solunum_hizi

            }
            aciliyet, gerekceler = vital_kontrol(hasta)
            travma, temiz = travma_panik_suzgeci(sikayet)
            protokol = protokol_ara(temiz)
            with st.spinner("Triyaj Değerlendirmesi Yapılıyor..."):
                sonuc = sikayet_analiz(temiz,yas,kronik_hastalık,protokol)
            if travma:
                aciliyet = "Kırmızı"
                gerekceler.append("Açık Travmalı Hasta")
            oncelik = {"Yeşil": 1, "Sarı": 2, "Kırmızı": 3}
            if oncelik.get(sonuc["aciliyet"], 1) > oncelik.get(aciliyet, 1):
                aciliyet = sonuc["aciliyet"]
            if protokol is not None:
                kilavuz_bilgisi = f"{protokol["kod"]} - {protokol["baslik"]} ({protokol["kaynak"]})"
            else:
                kilavuz_bilgisi = None
            st.session_state["hastalar"].append({
                "isim":isim,
                "yas":yas,
                "cinsiyet":cinsiyet,
                "kronik_hastalık":kronik_hastalık,
                "sikayet":temiz,
                "aciliyet":aciliyet,
                "gerekceler":gerekceler,
                "semptomlar":sonuc["semptomlar"],
                "etkilenen_bolge":sonuc["etkilenen_bolge"],
                "brans": sonuc["brans"],
                "on_ozet":sonuc["on_ozet"],
                "kilavuz_bilgisi":kilavuz_bilgisi,
                "onay_durumu":"Onay Bekliyor",
                "onay_zamani":None
            })
            st.success("Kaydınız Alındı!")

with tab2:
    sifre = "doktor1234"
    if not st.session_state["hekim_giris"]:
        kod = st.text_input("Hekim Kodu:", type="password", width=130)
        if st.button("Giriş", type="primary", width=130):
            if sifre == kod:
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
                "isim": "Ad Soyad",
                "yas": "Yaş",
                "cinsiyet": "Cinsiyet",
                "kronik_hastalık": "Kronik Hastalık",
                "sikayet": "Şikâyet",
                "aciliyet": "Ön Triyaj Kodu",
                "gerekceler": "Kural Motoru Gerekçeleri",
                "semptomlar": "Tespit Edilen Semptomlar",
                "etkilenen_bolge": "Etkilenen Bölge",
                "brans": "Önerilen Branş",
                "on_ozet": "Klinik Ön Özet",
                "kilavuz_bilgisi":"Dayandığı Kılavuz",
                "onay_durumu":"Durum",
                "onay_zamani":"Onay Zamanı"
            }
            sira = {"Kırmızı":1, "Sarı":2, "Yeşil":3}
            def oncelik_getir(hasta):
                return sira.get(hasta["aciliyet"], 3)
            sirali_hastalar = sorted(st.session_state["hastalar"], key=oncelik_getir)
            for i,hasta in enumerate(sirali_hastalar):
                with st.expander(f"**ACİLİYET**: {hasta["aciliyet"]} | **Hasta**: {hasta["isim"]} **Onay Durumu**: {hasta["onay_durumu"]}"):
                    for anahtar, deger in hasta.items():
                        if deger is None or deger == "" or deger == []:
                            pass
                        else:
                            baslik = etiketler.get(anahtar, anahtar)
                            if isinstance(deger, list):
                                deger = ", ".join(deger)
                            st.write(f"**{baslik}:** {deger}")
                    if hasta["onay_durumu"] == "Onay Bekliyor":
                        yeni_aciliyet = st.selectbox("Kodu Revize Et", ["Kırmızı","Sarı","Yeşil"], width=120, key=f"secim_{i}")
                        if st.button("Onayla", type="primary", key=f"onay{i}"):
                            if hasta["aciliyet"] == yeni_aciliyet:
                                hasta["onay_durumu"] = "Onaylandı"
                            else:
                                hasta["aciliyet"] = yeni_aciliyet
                                hasta["onay_durumu"] = "Revize Edildi"
                            hasta["onay_zamani"] = datetime.now().strftime("%d.%m.%Y %H:%M")
                            st.rerun()
                    else:
                        st.success(f"{hasta['onay_durumu']} — {hasta['onay_zamani']}")

with tab3:
    st.subheader("Acil Servis Klinik Karar Destek ve Ön Triyaj Portalı")
    st.info(
        "Bu arayüz bir **prototip / önizleme** sürümüdür. İleri aşamada acil servis "
        "kiosk ve medikal ölçüm cihazlarıyla entegre edilerek vital bulguların "
        "(tansiyon, nabız, SpO₂, ateş, solunum hızı) doğrudan cihazlardan otomatik "
        "alınması hedeflenmektedir."
    )

    col_a, col_b = st.columns(2)
    with col_a:
        st.write("#### Sistem Nasıl Çalışır?")
        st.write(
            """
            1. **Hasta Girişi:** Başvuran hastanın demografik bilgileri, varsa vital ölçümleri ve şikâyet özeti kayıt altına alınır.
            2. **Kural Motoru & Ön Triyaj:** Kritik vital eşik değerleri ve şikâyet bulguları; *T.C. Sağlık Bakanlığı Renk Kodlu Triyaj Düzenlemesi* ile uluslararası *ESI* ve *MTS* kriterleri doğrultusunda değerlendirilir.
            3. **Hekim Onay Paneli:** Sistemin ürettiği ön değerlendirme kesin karar değildir; tüm başvurular sorumlu hekimin onay veya revizyon ekranına düşer.
            """
        )

    with col_b:
        st.write("#### Triyaj Renk Kodları")
        st.write(
            """
            -  **Kırmızı Alan (Çok Acil):** Hayati tehlike taşıyan, derhal müdahale gerektiren vakalar.
            -  **Sarı Alan (Acil):** Hayati tehlikesi stabil ancak kısa sürede hekim değerlendirmesi gerektiren vakalar.
            -  **Yeşil Alan (Acil Olmayan):** Genel durumu stabil, ayaktan değerlendirilebilecek başvurular.
            """
        )

    st.divider()
    st.caption(
        "Uyarı: Bu portal yalnızca klinik karar destek amaçlıdır; tanı koymaz ve hekim "
        "kararının yerine geçmez. Test ve geliştirme sürecinde gerçek hasta verisi kullanılmamaktadır."
    )
