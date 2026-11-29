# Kaynak: T.C. Sağlık Bakanlığı - Yataklı Sağlık Tesislerinde Acil Servis Hizmetlerinin
# Uygulama Usul ve Esasları Hakkında Tebliğ (Resmî Gazete: 13.09.2022, Sayı: 31952)
# ile uluslararası ESI ve MTS triyaj kriterleri.

PROTOKOLLER = [
    {
        "kod": "SB-31952-K01",
        "baslik": "Akut Göğüs Ağrısı ve Kardiyak Risk",
        "kaynak": "T.C. Sağlık Bakanlığı Tebliği (31952) - Kırmızı Alan / MTS",
        "aciliyet": "Kırmızı",
        "brans": "Kardiyoloji",
        "anahtar_kelimeler": ["göğüs", "kalp", "sol kol", "sıkışma", "çarpıntı", "baskı"],
        "ozet": "Şiddetli göğüs ağrısı ve akut koroner sendrom şüphesi doğrudan hayati tehlike kapsamındadır; kayıt bekletilmeksizin kırmızı alana alınmalıdır."
    },
    {
        "kod": "SB-31952-K02",
        "baslik": "Ani Solunum Sıkıntısı ve Havayolu Riski",
        "kaynak": "T.C. Sağlık Bakanlığı Tebliği (31952) - Kırmızı Alan / ESI-1",
        "aciliyet": "Kırmızı",
        "brans": "Göğüs Hastalıkları / Acil Tıp",
        "anahtar_kelimeler": ["nefes alamıyorum", "boğulma", "havayolu", "morarma", "nefes darlığı", "hırıltı"],
        "ozet": "Havayolu tıkanıklığı veya ani gelişen ağır solunum sıkıntısı acil resüsitasyon ve kırmızı alan müdahalesi gerektirir."
    },
    {
        "kod": "SB-31952-K03",
        "baslik": "Bilinç Kaybı, Koma ve Akut Nörolojik Defisit",
        "kaynak": "T.C. Sağlık Bakanlığı Tebliği (31952) - Kırmızı Alan / ESI-1",
        "aciliyet": "Kırmızı",
        "brans": "Nöroloji",
        "anahtar_kelimeler": ["bilinç", "bayıldı", "koma", "felç", "konuşamıyor", "nöbet", "sara", "uyuşma"],
        "ozet": "Bilinç kaybı, koma, aktif nöbet veya akut inme bulguları derhal kırmızı alan müdahalesi gerektirir."
    },
    {
        "kod": "SB-31952-K04",
        "baslik": "Majör Travma, Yoğun Kanama ve Ciddi Zehirlenme",
        "kaynak": "T.C. Sağlık Bakanlığı Tebliği (31952) - Kırmızı Alan",
        "aciliyet": "Kırmızı",
        "brans": "Acil Tıp / Genel Cerrahi",
        "anahtar_kelimeler": ["trafik kazası", "bıçak", "silah", "yoğun kanama", "kanama", "zehirlenme", "yüksekten düşme"],
        "ozet": "Majör travma, durdurulamayan iç/dış kanama veya ciddi zehirlenme vakaları bekletilmeden kırmızı alana alınır."
    },
    {
        "kod": "SB-31952-K05",
        "baslik": "Anafilaksi ve Şiddetli Alerjik Reaksiyon",
        "kaynak": "T.C. Sağlık Bakanlığı Tebliği (31952) - Kırmızı Alan / MTS",
        "aciliyet": "Kırmızı",
        "brans": "Acil Tıp / İmmünoloji",
        "anahtar_kelimeler": ["anafilaksi", "boğazım şişti", "dilim şişti", "yüzüm şişti", "şiddetli alerji", "arı soktu"],
        "ozet": "Havayolu ödemi veya hipotansiyon eşlik eden ağır alerjik reaksiyonlar anafilaksi riski nedeniyle acil kırmızı alan müdahalesi gerektirir."
    },
    {
        "kod": "SB-31952-K06",
        "baslik": "Geniş ve Derin Yanıklar",
        "kaynak": "T.C. Sağlık Bakanlığı Tebliği (31952) - Kırmızı Alan / ESI-1",
        "aciliyet": "Kırmızı",
        "brans": "Yanık Merkezi / Plastik Cerrahi",
        "anahtar_kelimeler": ["yanık", "yandım", "kaynar su", "elektrik çarptı", "kimyasal yanık", "alev"],
        "ozet": "Geniş vücut yüzeyini, yüzü veya havayolunu etkileyen yanıklar ile elektrik/kimyasal yanıklar kırmızı alanda değerlendirilir."
    },
    {
        "kod": "SB-31952-K07",
        "baslik": "Akut Diyabetik Acil (Hipoglisemi / Ketoasidoz)",
        "kaynak": "T.C. Sağlık Bakanlığı Tebliği (31952) - Kırmızı Alan / ESI-2",
        "aciliyet": "Kırmızı",
        "brans": "Dahiliye / Endokrinoloji",
        "anahtar_kelimeler": ["şekerim düştü", "şeker koması", "hipoglisemi", "şekerim çok yüksek", "insülin", "diyabet"],
        "ozet": "Bilinç değişikliği, soğuk terleme veya ağır metabolik bozulma ile seyreden diyabetik aciller acil kırmızı alan müdahalesi gerektirir."
    },
    {
        "kod": "SB-31952-K08",
        "baslik": "Obstetrik Acil ve Gebelikte Şiddetli Kanama",
        "kaynak": "T.C. Sağlık Bakanlığı Tebliği (31952) - Kırmızı Alan / MTS",
        "aciliyet": "Kırmızı",
        "brans": "Kadın Hastalıkları ve Doğum",
        "anahtar_kelimeler": ["hamileyim", "gebe", "suyum geldi", "doğum sancısı", "düşük", "gebelikte kanama"],
        "ozet": "Gebelikte şiddetli vajinal kanama, aktif doğum eylemi veya eklampsi bulguları bekletilmeksizin kırmızı alana alınmalıdır."
    },
    {
        "kod": "SB-31952-S01",
        "baslik": "Şiddetli Karın Ağrısı ve İnatçı Kusma",
        "kaynak": "T.C. Sağlık Bakanlığı Tebliği (31952) - Sarı Alan / ESI-2",
        "aciliyet": "Sarı",
        "brans": "Genel Cerrahi / Dahiliye",
        "anahtar_kelimeler": ["karın", "karnım", "apandisit", "kusma", "kusuyorum", "bulantı", "mide", "sağ alt"],
        "ozet": "Şiddetli karın ağrısı (özellikle 65 yaş üstü) ve inatçı kusmalar akut batın açısından kısa sürede sarı alanda değerlendirilmelidir."
    },
    {
        "kod": "SB-31952-S02",
        "baslik": "Kırık Şüphesi, Ekstremite Deformitesi ve Derin Kesi",
        "kaynak": "T.C. Sağlık Bakanlığı Tebliği (31952) - Sarı Alan / MTS",
        "aciliyet": "Sarı",
        "brans": "Ortopedi ve Travmatoloji",
        "anahtar_kelimeler": ["kırık", "çıkık", "burkulma", "şişlik", "derin kesi", "kesik", "dikiş", "kolum", "bacağım"],
        "ozet": "Şekil bozukluğu veya ezilme şüphesi olan ekstremite yaralanmaları ile dikiş gerektiren derin kesiler sarı alan kapsamındadır."
    },
    {
        "kod": "SB-31952-S03",
        "baslik": "Yüksek Ateş, Enfeksiyon ve Riskli Hasta Ateşi",
        "kaynak": "T.C. Sağlık Bakanlığı Tebliği (31952) - Sarı Alan / ESI-3",
        "aciliyet": "Sarı",
        "brans": "Dahiliye / Enfeksiyon Hastalıkları",
        "anahtar_kelimeler": ["yüksek ateş", "ateş", "titreme", "üşüme", "enfeksiyon"],
        "ozet": "Yüksek ateş ve özellikle kronik hastalığı veya bağışıklık baskılanması bulunan bireylerdeki ateşli tablolar sarı alanda değerlendirilir."
    },
    {
        "kod": "SB-31952-S04",
        "baslik": "Kafa Travması (Bilinci Açık) ve Şiddetli Baş Ağrısı",
        "kaynak": "T.C. Sağlık Bakanlığı Tebliği (31952) - Sarı Alan / MTS",
        "aciliyet": "Sarı",
        "brans": "Nöroloji / Beyin Cerrahisi",
        "anahtar_kelimeler": ["kafamı çarptım", "başımı vurdum", "şiddetli baş ağrısı", "migren", "baş dönmesi", "hafıza kaybı"],
        "ozet": "Bilinci açık ancak amnezi veya kusma eşlik eden kafa travmaları ile ani gelişen şiddetli baş ağrıları sarı alanda izlenir."
    },
    {
        "kod": "SB-31952-S05",
        "baslik": "Böbrek Taşı (Renal Kolik) ve İdrar Yolu Acilleri",
        "kaynak": "T.C. Sağlık Bakanlığı Tebliği (31952) - Sarı Alan / ESI-3",
        "aciliyet": "Sarı",
        "brans": "Üroloji",
        "anahtar_kelimeler": ["böbrek", "böbrek taşı", "yan ağrısı", "idrar yapamıyorum", "idrarda kan", "kasık ağrısı"],
        "ozet": "Şiddetli yan ağrısı, hematüri veya akut idrar retansiyonu sarı alanda analjezi ve ürolojik değerlendirme gerektirir."
    },
    {
        "kod": "SB-31952-S06",
        "baslik": "Göz Yaralanması ve Ani Görme Kaybı",
        "kaynak": "T.C. Sağlık Bakanlığı Tebliği (31952) - Sarı Alan / MTS",
        "aciliyet": "Sarı",
        "brans": "Göz Hastalıkları",
        "anahtar_kelimeler": ["gözüm", "göremiyorum", "gözüme kaçtı", "görme kaybı", "göz yaralanması"],
        "ozet": "Göz travması, kimyasal madde teması veya ani gelişen görme bulanıklığı/kaybı hızlı oftalmolojik değerlendirme gerektirir."
    },
    {
        "kod": "SB-31952-S07",
        "baslik": "Akut Psikiyatrik Kriz ve Kendine Zarar Verme Riski",
        "kaynak": "T.C. Sağlık Bakanlığı Tebliği (31952) - Sarı Alan / ESI-2",
        "aciliyet": "Sarı",
        "brans": "Psikiyatri",
        "anahtar_kelimeler": ["intihar", "kendime zarar", "panik atak", "halüsinasyon", "sinir krizi"],
        "ozet": "Kendine zarar verme riski taşıyan veya akut psikiyatrik stres tablosundaki hastalar güvenli ortamda sarı alanda değerlendirilir."
    },
    {
        "kod": "SB-31952-Y01",
        "baslik": "Basit Üst Solunum Yolu ve Hafif Ağrılar",
        "kaynak": "T.C. Sağlık Bakanlığı Tebliği (31952) - Yeşil Alan",
        "aciliyet": "Yeşil",
        "brans": "Acil Poliklinik / Aile Hekimliği",
        "anahtar_kelimeler": ["nezle", "grip", "soğuk algınlığı", "boğaz", "burun akıntısı", "öksürük", "hafif baş", "sıyrık"],
        "ozet": "Hayati tehlike taşımayan basit üst solunum yolu belirtileri, yüzeyel sıyrıklar ve genel durumu stabil hafif yakınmalar yeşil alanda değerlendirilir."
    },
    {
        "kod": "SB-31952-Y02",
        "baslik": "Basit Cilt Döküntüsü ve Hafif Kas-Eklem Yakınmaları",
        "kaynak": "T.C. Sağlık Bakanlığı Tebliği (31952) - Yeşil Alan",
        "aciliyet": "Yeşil",
        "brans": "Acil Poliklinik / Dermatoloji",
        "anahtar_kelimeler": ["kaşıntı", "döküntü", "kızarıklık", "bel ağrısı", "boyun tutulması", "kas ağrısı", "eklem ağrısı"],
        "ozet": "Sistemik bulgusu olmayan hafif cilt döküntüleri ile genel durumu stabil kronik kas-eklem ağrıları yeşil alan kapsamındadır."
    },
]

def protokol_ara(sikayet):
    metin = sikayet.lower()
    en_iyi_protokol = None
    en_yuksek_puan = 0
    for protokol in PROTOKOLLER:
        puan = 0
        for kelime in protokol["anahtar_kelimeler"]:
            if kelime in metin:
                puan += 1
        if puan > en_yuksek_puan:
            en_yuksek_puan = puan
            en_iyi_protokol = protokol
    return en_iyi_protokol