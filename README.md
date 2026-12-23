<div align="center">

# 🤖 Discord Bot (`$`)

**A lightweight `discord.py` bot featuring mini-games, utilities, local meme uploads, random animal APIs, and live latency status.**

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![discord.py](https://img.shields.io/badge/discord.py-2.x-5865F2?style=for-the-badge&logo=discord&logoColor=white)
![Requests](https://img.shields.io/badge/Library-requests-2CA5E0?style=for-the-badge)
![Prefix](https://img.shields.io/badge/Prefix-%24-success?style=for-the-badge)

[**English**](README.md) • [**Türkçe**](README_tr.md)

</div>

---

## 📋 Commands

| Command | Description |
| :--- | :--- |
| `$hello` | Sends a greeting message introducing the bot. |
| `$heh [count_heh]` | Repeats `"he"` (`10000` times by default). |
| `$help` | Prints a custom command list message. |
| `$tahminoyunu` | Starts a `1–100` number guessing game (30s timeout). |
| `$zar` | Rolls a `1–6` die. |
| `$sifreOlustur` | Generates a 20-character password (digits, letters, symbols). |
| `$date` | Displays the current date and time (`DD/MM/YYYY HH:MM:SS`). |
| `$mem` | Sends a random image from the local `images/` directory. |
| `$duck` | Fetches a random duck image from `random-d.uk`. |
| `$dog` | Fetches a random dog image from `random.dog`. |
| `$fox` | Fetches a random fox image from `randomfox.ca`. |
| `$durum` | Reports bot latency (`ms`) and a random animal image. |

---

## 🚀 Setup

1. **Install dependencies**
   ```bash
   pip install discord.py requests
   ```
2. **Prepare local memes**
   Create an `images/` folder in the same directory as your bot script and place image files inside it for `$mem`.
3. **Enable Discord Intents**
   In the Discord Developer Portal, enable **Message Content Intent** under your bot's settings.
4. **Configure token & run**
   Replace `"GİZLİ TOKEN BURAYA"` with your bot token (or load it from an environment variable such as `DISCORD_TOKEN`) and start the bot:
   ```bash
   python bot.py
   ```

---

## 📝 Notes
- Defining a custom `@bot.command() async def help(ctx):` overrides `discord.py`'s built-in help command.
- `$tahminoyunu` and `$mem` do not currently wrap `TimeoutError`, `ValueError`, or missing-file errors in `try/except`.

<div align="center">

*Built with `discord.py` • [Türkçe README'ye geç](README_tr.md)*

</div>
