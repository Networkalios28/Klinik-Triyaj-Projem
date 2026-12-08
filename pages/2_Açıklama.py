import os
import streamlit as st

st.set_page_config(page_title="Açıklama - Klinik Triyaj", layout="wide")

st.subheader("Acil Servis Klinik Karar Destek ve Ön Triyaj Portalı")
st.info(
    "Bu arayüz bir **prototip / önizleme** sürümüdür. Triyaj personeli girişi ve "
    "hekim onay paneli ayrı sayfalarda çalışır ve tüm başvurular ortak bir SQLite "
    "veritabanında kalıcı olarak saklanır. İleri aşamada medikal ölçüm cihazlarıyla "
    "entegre edilerek vital bulguların doğrudan cihazlardan alınması hedeflenmektedir."
)

col_a, col_b = st.columns(2)
with col_a:
    st.markdown("#### Sistem Nasıl Çalışır?")
    st.markdown(
        """
        1. **Triyaj Personeli Girişi:** Başvuran hastanın demografik bilgileri, varsa vital ölçümleri ve şikâyet özeti kayıt altına alınır.
        2. **Kural Motoru & Protokol Eşleştirme:** Yaşa uyarlanmış kritik vital eşikleri ve şikâyet bulguları; *T.C. Sağlık Bakanlığı Renk Kodlu Triyaj Düzenlemesi (31952)* ile uluslararası *ESI* ve *MTS* kriterleri doğrultusunda değerlendirilir.
        3. **Hekim Onay Paneli:** Sistemin ürettiği ön değerlendirme kesin karar değildir; tüm başvurular sorumlu hekimin onay veya revizyon ekranına düşer ve eski/yeni kod geçmişiyle saklanır.
        """
    )

with col_b:
    st.markdown("#### Triyaj Renk Kodları")
    st.markdown(
        """
        - **Kırmızı Alan (Çok Acil):** Hayati tehlike taşıyan, derhal müdahale gerektiren vakalar.
        - **Sarı Alan (Acil):** Hayati tehlikesi stabil ancak kısa sürede hekim değerlendirmesi gerektiren vakalar.
        - **Yeşil Alan (Acil Olmayan):** Genel durumu stabil, ayaktan değerlendirilebilecek başvurular.
        """
    )

st.divider()
st.markdown("#### Hedeflenen Donanım Entegrasyonu (Akıllı Triyaj Kiosku)")
st.write(
    "Bu çalışma şu aşamada **yazılım prototipi** olarak geliştirilmiştir; vital bulgular "
    "mevcut sürümde triyaj personeli veya simülasyon amacıyla manuel girilmektedir. "
    "Donanım aşamasında **Raspberry Pi, MAX30102 (SpO₂/Nabız), MLX90614 (Temassız Ateş), "
    "entegre tansiyon manşonu ve 58mm termal yazıcı** içeren kiosk tasarımıyla "
    "tüm yaşamsal verilerin doğrudan sensörlerden otomatik aktarılması hedeflenmektedir."
)
if os.path.exists("assets/kiosk_prototip.jpg"):
    st.image("assets/kiosk_prototip.jpg", caption="Akıllı Klinik Triyaj Kiosku — Hedeflenen Donanım ve İç Aksam Tasarımı", use_container_width=True)

st.divider()
st.caption(
    "Uyarı: Bu portal yalnızca klinik karar destek amaçlıdır; tanı koymaz ve hekim "
    "kararının yerine geçmez. Test ve geliştirme sürecinde gerçek hasta verisi kullanılmamaktadır."
)
