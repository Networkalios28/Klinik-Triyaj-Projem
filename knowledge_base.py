# Not: K01-Y02 kodları proje içi tanımlayıcı kodlardır (resmî madde numarası değildir).
# Dayandığı kaynaklar:
# - T.C. Sağlık Bakanlığı (2022), Yataklı Sağlık Tesislerinde Acil Servis Hizmetlerinin
#   Uygulama Usul ve Esasları Hakkında Tebliğ (Resmî Gazete: 13.09.2022, Sayı: 31952), Madde 8 ve EK-1
# - Gilboy vd. (2012), Emergency Severity Index (ESI) Version 4 Implementation Handbook (AHRQ)
# - Mackway-Jones vd. (2013), Emergency Triage: Manchester Triage Group (3rd ed.)

from rules import turkce_kucult, olumsuz_mu

PROTOKOLLER = [
    {
        "kod": "K01",
        "baslik": "Akut Göğüs Ağrısı ve Kardiyak Risk",
        "kaynak": "Tebliğ (31952) Madde 8 / EK-1 Kırmızı Alan; ESI v4 Bölüm 3 (s. 14-18); MTS Göğüs Ağrısı Akışı",
        "aciliyet": "Kırmızı",
        "brans": "Kardiyoloji",
        "anahtar_kelimeler": ["göğüs", "göğsüm", "kalp", "sol kol", "sıkış", "çarpıntı", "baskı"],
        "ozet": "Şiddetli göğüs ağrısı ve akut koroner sendrom şüphesi doğrudan hayati tehlike kapsamındadır; kayıt bekletilmeksizin kırmızı alana alınmalıdır."
    },
    {
        "kod": "K02",
        "baslik": "Ani Solunum Sıkıntısı ve Havayolu Riski",
        "kaynak": "Tebliğ (31952) Madde 8 / EK-1 Kırmızı Alan; ESI v4 Bölüm 2 (ESI-1, s. 9-12); MTS Solunum Sıkıntısı Akışı",
        "aciliyet": "Kırmızı",
        "brans": "Göğüs Hastalıkları / Acil Tıp",
        "anahtar_kelimeler": ["nefes alam", "nefes dar", "nefesim dar", "boğul", "havayolu", "morar", "hırıltı"],
        "ozet": "Havayolu tıkanıklığı veya ani gelişen ağır solunum sıkıntısı acil resüsitasyon ve kırmızı alan müdahalesi gerektirir."
    },
    {
        "kod": "K03",
        "baslik": "Bilinç Kaybı, Koma ve Akut Nörolojik Defisit",
        "kaynak": "Tebliğ (31952) Madde 8 / EK-1 Kırmızı Alan; ESI v4 Bölüm 2-3 (s. 10-16); MTS Bilinç Değişikliği / İnme Akışı",
        "aciliyet": "Kırmızı",
        "brans": "Nöroloji",
        "anahtar_kelimeler": ["bilinç", "bayıl", "koma", "felç", "konuşam", "yüzü kay", "kaldıram", "nöbet", "sara", "uyuşma"],
        "ozet": "Bilinç kaybı, koma, aktif nöbet veya akut inme bulguları derhal kırmızı alan müdahalesi gerektirir."
    },
    {
        "kod": "K04",
        "baslik": "Majör Travma, Yoğun Kanama ve Ciddi Zehirlenme",
        "kaynak": "Tebliğ (31952) Madde 8 / EK-1 Kırmızı Alan; ESI v4 Bölüm 2-3 (s. 10-17); MTS Majör Travma / Zehirlenme Akışı",
        "aciliyet": "Kırmızı",
        "brans": "Acil Tıp / Genel Cerrahi",
        "anahtar_kelimeler": [
            "trafik kazası", "bıçaklan", "bıçak saplan", "silah", "yoğun kanama",
            "durdurulamayan kanama", "zehirlen", "çamaşır suyu", "tuz ruhu",
            "fare zehri", "ilaç içti", "ilaç yuttu", "deterjan içti", "deterjan yuttu",
            "kimyasal içti", "kimyasal yuttu", "yüksekten düş"
        ],
        "ozet": "Majör travma, durdurulamayan iç/dış kanama veya ciddi zehirlenme vakaları bekletilmeden kırmızı alana alınır."
    },
    {
        "kod": "K05",
        "baslik": "Anafilaksi ve Şiddetli Alerjik Reaksiyon",
        "kaynak": "Tebliğ (31952) Madde 8 / EK-1 Kırmızı Alan; ESI v4 Bölüm 2 (s. 11); MTS Alerji Akışı",
        "aciliyet": "Kırmızı",
        "brans": "Acil Tıp / İmmünoloji",
        "anahtar_kelimeler": ["anafilaksi", "boğazım şiş", "dilim şiş", "yüzüm şiş", "dudağım şiş", "boğazı şiş", "dili şiş", "şişiyor", "şiddetli alerji", "arı sok"],
        "ozet": "Havayolu ödemi veya hipotansiyon eşlik eden ağır alerjik reaksiyonlar anafilaksi riski nedeniyle acil kırmızı alan müdahalesi gerektirir."
    },
    {
        "kod": "K06",
        "baslik": "Geniş ve Derin Yanıklar",
        "kaynak": "Tebliğ (31952) Madde 8 / EK-1 Kırmızı Alan; ESI v4 Bölüm 2-3 (s. 11-16); MTS Yanıklar Akışı",
        "aciliyet": "Kırmızı",
        "brans": "Yanık Merkezi / Plastik Cerrahi",
        "anahtar_kelimeler": ["yanık", "yandım", "kaynar su", "elektrik çarptı", "kimyasal yanık", "alev"],
        "ozet": "Geniş vücut yüzeyini, yüzü veya havayolunu etkileyen yanıklar ile elektrik/kimyasal yanıklar kırmızı alanda değerlendirilir."
    },
    {
        "kod": "K07",
        "baslik": "Akut Diyabetik Acil (Hipoglisemi / Ketoasidoz)",
        "kaynak": "Tebliğ (31952) Madde 8 / EK-1 Kırmızı Alan; ESI v4 Bölüm 2-3 (s. 10-16); MTS Diyabet Akışı",
        "aciliyet": "Kırmızı",
        "brans": "Dahiliye / Endokrinoloji",
        "anahtar_kelimeler": ["şekerim düştü", "şeker koması", "hipoglisemi", "şekerim çok yüksek", "insülin", "diyabet"],
        "ozet": "Bilinç değişikliği, soğuk terleme veya ağır metabolik bozulma ile seyreden diyabetik aciller acil kırmızı alan müdahalesi gerektirir."
    },
    {
        "kod": "K08",
        "baslik": "Obstetrik Acil ve Gebelikte Şiddetli Kanama",
        "kaynak": "Tebliğ (31952) Madde 8 / EK-1 Kırmızı Alan; ESI v4 Bölüm 3 (s. 16-18); MTS Gebelik Akışı",
        "aciliyet": "Kırmızı",
        "brans": "Kadın Hastalıkları ve Doğum",
        "anahtar_kelimeler": ["hamileyim", "gebe", "suyum geldi", "doğum sancısı", "düşük", "gebelikte kanama"],
        "ozet": "Gebelikte şiddetli vajinal kanama, aktif doğum eylemi veya eklampsi bulguları bekletilmeksizin kırmızı alana alınmalıdır."
    },
    {
        "kod": "S01",
        "baslik": "Şiddetli Karın Ağrısı ve İnatçı Kusma",
        "kaynak": "Tebliğ (31952) Madde 8 / EK-1 Sarı Alan; ESI v4 Bölüm 3-4 (s. 15-26); MTS Karın Ağrısı Akışı",
        "aciliyet": "Sarı",
        "brans": "Genel Cerrahi / Dahiliye",
        "anahtar_kelimeler": ["karın", "karnım", "apandisit", "kusma", "kusuyorum", "bulantı", "mide", "sağ alt"],
        "ozet": "Şiddetli karın ağrısı (özellikle 65 yaş üstü) ve inatçı kusmalar akut batın açısından kısa sürede sarı alanda değerlendirilmelidir."
    },
    {
        "kod": "S02",
        "baslik": "Kırık Şüphesi, Ekstremite Deformitesi ve Derin Kesi",
        "kaynak": "Tebliğ (31952) Madde 8 / EK-1 Sarı Alan; ESI v4 Bölüm 4 (s. 24-28); MTS Ekstremite / Yaralanma Akışı",
        "aciliyet": "Sarı",
        "brans": "Ortopedi ve Travmatoloji",
        "anahtar_kelimeler": ["kırık", "çıkık", "burkulma", "şişlik", "derin kesi", "kesik", "dikiş", "kolum", "bacağım"],
        "ozet": "Şekil bozukluğu veya ezilme şüphesi olan ekstremite yaralanmaları ile dikiş gerektiren derin kesiler sarı alan kapsamındadır."
    },
    {
        "kod": "S03",
        "baslik": "Yüksek Ateş, Enfeksiyon ve Riskli Hasta Ateşi",
        "kaynak": "Tebliğ (31952) Madde 8 / EK-1 Sarı Alan; ESI v4 Bölüm 5 (s. 35-38); MTS Ateş Akışı",
        "aciliyet": "Sarı",
        "brans": "Dahiliye / Enfeksiyon Hastalıkları",
        "anahtar_kelimeler": ["yüksek ateş", "ateş", "titreme", "üşüme", "enfeksiyon"],
        "ozet": "Yüksek ateş ve özellikle kronik hastalığı veya bağışıklık baskılanması bulunan bireylerdeki ateşli tablolar sarı alanda değerlendirilir."
    },
    {
        "kod": "S04",
        "baslik": "Kafa Travması (Bilinci Açık) ve Şiddetli Baş Ağrısı",
        "kaynak": "Tebliğ (31952) Madde 8 / EK-1 Sarı Alan; ESI v4 Bölüm 3 (s. 16-18); MTS Kafa Yaralanması / Baş Ağrısı Akışı",
        "aciliyet": "Sarı",
        "brans": "Nöroloji / Beyin Cerrahisi",
        "anahtar_kelimeler": ["kafamı çarptım", "başımı vurdum", "şiddetli baş ağrısı", "migren", "baş dönmesi", "hafıza kaybı"],
        "ozet": "Bilinci açık ancak amnezi veya kusma eşlik eden kafa travmaları ile ani gelişen şiddetli baş ağrıları sarı alanda izlenir."
    },
    {
        "kod": "S05",
        "baslik": "Böbrek Taşı (Renal Kolik) ve İdrar Yolu Acilleri",
        "kaynak": "Tebliğ (31952) Madde 8 / EK-1 Sarı Alan; ESI v4 Bölüm 3-4 (s. 19-27); MTS Üriner Problemler Akışı",
        "aciliyet": "Sarı",
        "brans": "Üroloji",
        "anahtar_kelimeler": ["böbrek", "böbrek taşı", "yan ağrısı", "idrar yapamıyorum", "idrarda kan", "kasık ağrısı"],
        "ozet": "Şiddetli yan ağrısı, hematüri veya akut idrar retansiyonu sarı alanda analjezi ve ürolojik değerlendirme gerektirir."
    },
    {
        "kod": "S06",
        "baslik": "Göz Yaralanması ve Ani Görme Kaybı",
        "kaynak": "Tebliğ (31952) Madde 8 / EK-1 Sarı Alan; ESI v4 Bölüm 3 (s. 17); MTS Göz Problemleri Akışı",
        "aciliyet": "Sarı",
        "brans": "Göz Hastalıkları",
        "anahtar_kelimeler": ["gözüm", "göremiyorum", "gözüme kaçtı", "görme kaybı", "göz yaralanması"],
        "ozet": "Göz travması, kimyasal madde teması veya ani gelişen görme bulanıklığı/kaybı hızlı oftalmolojik değerlendirme gerektirir."
    },
    {
        "kod": "S07",
        "baslik": "Akut Psikiyatrik Kriz ve Kendine Zarar Verme Riski",
        "kaynak": "Tebliğ (31952) Madde 8 / EK-1 Sarı Alan; ESI v4 Bölüm 3 (s. 17-19); MTS Kendine Zarar Verme Akışı",
        "aciliyet": "Sarı",
        "brans": "Psikiyatri",
        "anahtar_kelimeler": ["intihar", "kendime zarar", "panik atak", "halüsinasyon", "sinir krizi"],
        "ozet": "Kendine zarar verme riski taşıyan veya akut psikiyatrik stres tablosundaki hastalar güvenli ortamda sarı alanda değerlendirilir."
    },
    {
        "kod": "Y01",
        "baslik": "Basit Üst Solunum Yolu ve Hafif Ağrılar",
        "kaynak": "Tebliğ (31952) Madde 8 / EK-1 Yeşil Alan (1-2); ESI v4 Bölüm 4 (ESI 4-5, s. 24-29)",
        "aciliyet": "Yeşil",
        "brans": "Acil Poliklinik / Aile Hekimliği",
        "anahtar_kelimeler": ["nezle", "grip", "soğuk algınlığı", "boğaz", "burun akıntısı", "öksürük", "hafif baş", "sıyrık"],
        "ozet": "Hayati tehlike taşımayan basit üst solunum yolu belirtileri, yüzeyel sıyrıklar ve genel durumu stabil hafif yakınmalar yeşil alanda değerlendirilir."
    },
    {
        "kod": "Y02",
        "baslik": "Basit Cilt Döküntüsü ve Hafif Kas-Eklem Yakınmaları",
        "kaynak": "Tebliğ (31952) Madde 8 / EK-1 Yeşil Alan (1-2); ESI v4 Bölüm 4 (ESI 4-5, s. 24-29); MTS Döküntü Akışı",
        "aciliyet": "Yeşil",
        "brans": "Acil Poliklinik / Dermatoloji",
        "anahtar_kelimeler": ["kaşıntı", "döküntü", "kızarıklık", "bel ağrısı", "boyun tutulması", "kas ağrısı", "eklem ağrısı"],
        "ozet": "Sistemik bulgusu olmayan hafif cilt döküntüleri ile genel durumu stabil kronik kas-eklem ağrıları yeşil alan kapsamındadır."
    },
]

def protokol_ara(sikayet):
    metin = turkce_kucult(sikayet)
    en_iyi_protokol = None
    en_yuksek_puan = 0
    for protokol in PROTOKOLLER:
        puan = 0
        for kelime in protokol["anahtar_kelimeler"]:
            if kelime in metin and not olumsuz_mu(metin, kelime):
                puan += 1
        if puan > en_yuksek_puan:
            en_yuksek_puan = puan
            en_iyi_protokol = protokol
    return en_iyi_protokol