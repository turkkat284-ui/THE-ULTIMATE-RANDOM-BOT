<div align="center">THE-ULTIMATIVE-RANDOM-DISCORD-CHATBOT </div>

## English

A `discord.py` command bot (`$`) with mini-games, utilities, local meme uploads, random animal APIs, and a live status command.

### Features
- `$hello` — Sends a greeting message.
- `$heh [count_heh]` — Repeats `"he"` (`10000` times by default).
- `$help` — Prints a custom command list text.
- `$tahminoyunu` — Number guessing game (`1–100`, 30-second timeout).
- `$zar` — Rolls a `1–6` die.
- `$sifreOlustur` — Generates a 20-character password from digits, lowercase letters, and symbols.
- `$date` — Sends the current date and time (`DD/MM/YYYY HH:MM:SS`).
- `$mem` — Sends a random image from the local `images/` directory.
- `$duck` — Fetches a random duck image URL from `random-d.uk`.
- `$dog` — Fetches a random dog image URL from `random.dog`.
- `$fox` — Fetches a random fox image URL from `randomfox.ca`.
- `$durum` — Reports bot latency (`ms`) and a random animal image from one of the configured APIs.

### Setup
1. Install dependencies:
   ```bash
   pip install discord.py requests
   ```
2. Create an `images/` folder next to your script and add image files for `$mem`.
3. Enable **Message Content Intent** in the Discord Developer Portal.
4. Set your bot token (preferably via an environment variable such as `DISCORD_TOKEN` rather than hardcoding it) and run:
   ```bash
   python bot.py
   ```

### Notes
- The custom `@bot.command() async def help` overrides `discord.py`'s built-in help command.
- `$tahminoyunu` and `$mem` do not currently wrap `TimeoutError`, `ValueError`, or missing-file errors in `try/except`.

---

## Türkçe

Mini oyunlar, yardımcı araçlar, yerel meme gönderimi, rastgele hayvan API'leri ve durum sorgusu sunan `$` önekli bir `discord.py` botu.

### Komutlar
- `$hello` — Selamlama mesajı gönderir.
- `$heh [count_heh]` — `"he"` metnini tekrarlar (varsayılan: `10000`).
- `$help` — Özel komut listesi metnini gönderir.
- `$tahminoyunu` — `1–100` arası sayı tahmin oyunu (30 saniye zaman aşımı).
- `$zar` — `1–6` arası zar atar.
- `$sifreOlustur` — Rakam, küçük harf ve sembollerden 20 karakterlik şifre üretir.
- `$date` — Güncel tarih ve saati (`GG/AA/YYYY SS:DD:SN`) gönderir.
- `$mem` — Yerel `images/` klasöründen rastgele bir görsel yükler.
- `$duck` — `random-d.uk` üzerinden rastgele ördek görseli getirir.
- `$dog` — `random.dog` üzerinden rastgele köpek görseli getirir.
- `$fox` — `randomfox.ca` üzerinden rastgele tilki görseli getirir.
- `$durum` — Bot gecikmesini (`ms`) ve tanımlı hayvan API'lerinden rastgele bir görseli paylaşır.

### Kurulum
1. Bağımlılıkları kur:
   ```bash
   pip install discord.py requests
   ```
2. Betiğin yanında `images/` klasörü oluştur ve `$mem` komutu için görseller ekle.
3. Discord Developer Portal'da **Message Content Intent** seçeneğini aç.
4. Bot tokenini ayarla (mümkünse koda gömmek yerine `DISCORD_TOKEN` gibi bir ortam değişkeni kullan) ve çalıştır:
   ```bash
   python bot.py
   ```

### Notlar
- Özel `@bot.command() async def help` tanımı, `discord.py`'nin yerleşik yardım komutunu ezer.
- `$tahminoyunu` ve `$mem` komutlarında henüz `TimeoutError`, `ValueError` veya eksik dosya hataları için `try/except` koruması yok.
