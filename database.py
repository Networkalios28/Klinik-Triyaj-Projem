import sqlite3
import json
DB_DOSYASI = "triyaj.db"

def tablo_olustur():
    baglanti = sqlite3.connect(DB_DOSYASI)

    imlec = baglanti.cursor()

    imlec.execute(
        """
        CREATE TABLE IF NOT EXISTS hastalar ( 
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        isim TEXT,
        yas INTEGER,
        cinsiyet TEXT,
        kronik_hastalik TEXT,
        sikayet TEXT,
        ilk_aciliyet TEXT,
        aciliyet TEXT,
        gerekceler TEXT,
        semptomlar TEXT,
        etkilenen_bolge TEXT,
        brans TEXT,
        on_ozet TEXT,
        kilavuz_bilgisi TEXT,
        panik_notlari TEXT,
        onay_durumu TEXT,
        onay_zamani TEXT,
        hekim_notu TEXT
        )
        """
    )

    baglanti.commit()

    baglanti.close()

def hasta_ekle(hasta):
    baglanti = sqlite3.connect(DB_DOSYASI)
    imlec = baglanti.cursor()

    imlec.execute(
        """
        INSERT INTO hastalar (
        isim, yas, cinsiyet, kronik_hastalik, sikayet, ilk_aciliyet, aciliyet, gerekceler, semptomlar,
        etkilenen_bolge, brans, on_ozet, kilavuz_bilgisi, panik_notlari, onay_durumu, onay_zamani, hekim_notu
        )
        VALUES (
        ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
        )
        """,
        (
        hasta["isim"],
        hasta["yas"],
        hasta["cinsiyet"],
        hasta["kronik_hastalik"],
        hasta["sikayet"],
        hasta["ilk_aciliyet"],
        hasta["aciliyet"],
        json.dumps(hasta["gerekceler"], ensure_ascii=False),
        json.dumps(hasta["semptomlar"], ensure_ascii=False),
        hasta["etkilenen_bolge"],
        hasta["brans"],
        hasta["on_ozet"],
        hasta["kilavuz_bilgisi"],
        json.dumps(hasta["panik_notlari"], ensure_ascii=False),
        hasta["onay_durumu"],
        hasta["onay_zamani"],
        hasta["hekim_notu"]
    )
    )

    baglanti.commit()
    baglanti.close()

def hastalari_getir():
    baglanti = sqlite3.connect(DB_DOSYASI)
    baglanti.row_factory = sqlite3.Row
    imlec = baglanti.cursor()

    imlec.execute("SELECT * FROM hastalar")
    satirlar = imlec.fetchall()
    baglanti.close()

    hastalar = []
    for satir in satirlar:
        kayit = dict(satir)
        kayit["gerekceler"] = json.loads(kayit["gerekceler"])
        kayit["semptomlar"] = json.loads(kayit["semptomlar"])
        kayit["panik_notlari"] = json.loads(kayit["panik_notlari"]) 
        hastalar.append(kayit)
    return hastalar

def hasta_guncelle(hasta_id, yeni_aciliyet, onay_durumu, onay_zamani, hekim_notu):
    baglanti = sqlite3.connect(DB_DOSYASI)
    imlec = baglanti.cursor()

    imlec.execute(
        """
        UPDATE hastalar
        SET aciliyet = ?, onay_durumu = ?, onay_zamani = ?, hekim_notu = ?
        WHERE id = ?
        """,
        (yeni_aciliyet, onay_durumu, onay_zamani, hekim_notu, hasta_id)
    )
    baglanti.commit()
    baglanti.close()