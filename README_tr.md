<div align="center">

# 🤖 Discord Bot (`$`)

**Mini oyunlar, yardımcı araçlar, yerel meme gönderimi, rastgele hayvan API'leri ve anlık gecikme sorgusu sunan hafif bir `discord.py` botu.**

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![discord.py](https://img.shields.io/badge/discord.py-2.x-5865F2?style=for-the-badge&logo=discord&logoColor=white)
![Requests](https://img.shields.io/badge/K%C3%BCt%C3%BCphane-requests-2CA5E0?style=for-the-badge)
![Önek](https://img.shields.io/badge/%C3%96nek-%24-success?style=for-the-badge)

[**English**](README.md) • [**Türkçe**](README_tr.md)

</div>

---

## 📋 Komutlar

| Komut | Açıklama |
| :--- | :--- |
| `$hello` | Botu tanıtan bir selamlama mesajı gönderir. |
| `$heh [count_heh]` | `"he"` metnini tekrarlar (varsayılan: `10000`). |
| `$help` | Özel komut listesi metnini gönderir. |
| `$tahminoyunu` | `1–100` arası sayı tahmin oyununu başlatır (30 sn zaman aşımı). |
| `$zar` | `1–6` arası zar atar. |
| `$sifreOlustur` | Rakam, küçük harf ve sembollerden 20 karakterlik şifre üretir. |
| `$date` | Güncel tarih ve saati (`GG/AA/YYYY SS:DD:SN`) gösterir. |
| `$mem` | Yerel `images/` klasöründen rastgele bir görsel gönderir. |
| `$duck` | `random-d.uk` üzerinden rastgele ördek görseli getirir. |
| `$dog` | `random.dog` üzerinden rastgele köpek görseli getirir. |
| `$fox` | `randomfox.ca` üzerinden rastgele tilki görseli getirir. |
| `$durum` | Bot gecikmesini (`ms`) ve rastgele bir hayvan görselini paylaşır. |

---

## 🚀 Kurulum

1. **Bağımlılıkları kur**
   ```bash
   pip install discord.py requests
   ```
2. **Yerel görselleri hazırla**
   Bot dosyasının yanında `images/` klasörü oluştur ve `$mem` komutu için görseller ekle.
3. **Discord Intent ayarını aç**
   Discord Developer Portal'da bot ayarları altından **Message Content Intent** seçeneğini etkinleştir.
4. **Tokeni ayarla ve çalıştır**
   `"GİZLİ TOKEN BURAYA"` yerine bot tokenini yaz (veya `DISCORD_TOKEN` gibi bir ortam değişkeninden oku) ve başlat:
   ```bash
   python bot.py
   ```

---

## 📝 Notlar
- Özel `@bot.command() async def help(ctx):` tanımı, `discord.py`'nin yerleşik yardım komutunu ezer.
- `$tahminoyunu` ve `$mem` komutlarında henüz `TimeoutError`, `ValueError` veya eksik dosya hataları için `try/except` koruması yok.

<div align="center">

*`discord.py` ile geliştirildi • [Switch to English README](README.md)*

</div>
