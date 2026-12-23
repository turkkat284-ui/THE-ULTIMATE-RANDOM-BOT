import datetime  # Tarih ve saat işlemleri için standart modül
import random  # Rastgele sayı ve seçim üretmek için standart modül
import discord  # Discord API ile iletişim kuran ana kütüphane
from discord.ext import commands  # Komut tabanlı bot yapısı için yardımcı modül
import os  # İşletim sistemi ile etkileşim için standart modül
import requests  # HTTP istekleri yapmak için üçüncü taraf kütüphane


# =====================================
# ===== DEGISKENLER & FONKSIONLAR =====
# =====================================

# Varsayılan intent (olay izni) nesnesini oluşturur
intents = discord.Intents.default()
# Mesaj içeriklerini okuyabilmek için ayrıcalıklı intent'i açar
intents.message_content = True

# '$' öneki ve tanımlanan izinlerle bot örneğini oluşturur
bot = commands.Bot(command_prefix='$', intents=intents)

def get_duck_image_url():    
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']

def get_dog_image_url():    
    url = 'https://random.dog/woof.json'
    res = requests.get(url)
    data = res.json()
    return data['url']

def get_fox_image_url():    
    url = 'https://randomfox.ca/floof/'
    res = requests.get(url)
    data = res.json()
    return data['image']


# =================================
# ========== KOMUTLAR =============
# =================================

@bot.event
async def on_ready():
    # Bot Discord'a bağlanıp hazır olduğunda konsola bilgi yazar
    print(f'{bot.user} olarak giriş yaptık')


@bot.command()
async def hello(ctx):
    # Komutu çağıran kanala selamlama mesajı gönderir
    await ctx.send(f'Merhaba! Ben {bot.user}, bir Discord sohbet botuyum!')


@bot.command()
async def heh(ctx, count_heh=10000):
    # Verilen sayı kadar (varsayılan 10000) "he" tekrarlayıp gönderir
    await ctx.send("he" * count_heh)


@bot.command()
async def help(ctx):
    # Kullanılabilir komutları metin olarak listeler
    await ctx.send("Ben bir discord chat botuyum. $merhaba, $bye, $nasılsın, $yardım ve $tahminoyunu gibi komutlarimi kullanabilirsiniz.")


@bot.command()
async def tahminoyunu(ctx):
    # 1-100 aralığında gizli hedef sayıyı seçer
    secret_number = random.randint(1, 100)
    await ctx.send("Tahmin oyununa hoş geldiniz! 1 ile 100 arasında bir sayı tuttum. Tahmininizi girin.")

    # Yalnızca aynı kullanıcının aynı kanaldaki mesajını kabul eden filtre
    def kontrol(mesaj):
        return mesaj.author == ctx.author and mesaj.channel == ctx.channel

    # Kullanıcının cevabını 30 saniye boyunca bekler
    mesaj = await bot.wait_for('message', check=kontrol, timeout=30.0)

    # Gelen metni tam sayıya çevirir
    kullanici_tahmini = int(mesaj.content)

    # Tahmini gizli sayıyla karşılaştırıp geri bildirim verir
    if secret_number < kullanici_tahmini:
        await ctx.send(f"Çok yüksek! Tuttuğum sayı {secret_number} idi.")
    elif secret_number > kullanici_tahmini:
        await ctx.send(f"Çok düşük! Tuttuğum sayı {secret_number} idi.")
    else:
        await ctx.send("Tebrikler! Doğru tahmini yaptınız.")


@bot.command()
async def zar(ctx):
    # 1 ile 6 arasında rastgele bir zar sonucu gönderir
    await ctx.send(f"Zar: {random.randint(1, 6)}")


@bot.command()
async def sifreOlustur(ctx):
    # Seçim havuzu olarak tek birer rakam, harf ve sembol üretir
    random_number = random.choice(["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"])
    random_letter = random.choice('abcdefghijklmnopqrstuvwxyz')
    random_symbol = random.choice('!@#$%^&*()_+-=[]|;:,.<>?')

    # 20 adımlı döngüde bu üç değişkenden birini ekleyerek çıktı biriktirir
    sifre = ""
    for i in range(20):
        sifre += random.choice([random_number, random_letter, random_symbol])

    await ctx.send(f"Oluşturulan şifre: {sifre}")


@bot.command()
async def date(ctx):
    # Şu anki tarih ve saati GG/AA/YYYY SS:DD:SN formatında yollar
    await ctx.send(f"Bugün: {datetime.datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")


@bot.command()
async def mem(ctx):
    img_name = random.choice(os.listdir('images'))
    with open(f'images/{img_name}', 'rb') as f:
        picture = discord.File(f)

    await ctx.send(file=picture)


@bot.command()
async def duck(ctx):
    url = get_duck_image_url()
    await ctx.send(url)


@bot.command()
async def dog(ctx):
    url = get_dog_image_url()
    await ctx.send(url)


@bot.command()
async def fox(ctx):
    url = get_fox_image_url()
    await ctx.send(url)


@bot.command()
async def durum(ctx):
    # Botun gecikme süresini (ms) ve mevcut hayvan API'lerinden bir görseli birlikte gönderir
    gecikme_ms = round(bot.latency * 1000)
    kaynak = random.choice([
        ("Ördek", get_duck_image_url),
        ("Köpek", get_dog_image_url),
        ("Tilki", get_fox_image_url),
    ])
    etiket, gorsel_fonksiyonu = kaynak

    try:
        url = gorsel_fonksiyonu()
        await ctx.send(f"Bot aktif | Gecikme: {gecikme_ms} ms | Rastgele {etiket}: {url}")
    except Exception:
        await ctx.send(f"Bot aktif | Gecikme: {gecikme_ms} ms (görsel şu an alınamadı)")


# Botu gizli token ile başlatır
bot.run("GİZLİ TOKEN BURAYA")
