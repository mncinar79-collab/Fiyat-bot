import requests
from bs4 import BeautifulSoup
import time

# ================= Telegram Bildirim Fonksiyonu =================
def send_telegram_message(message):
    bot_token = "8255686125:AAH0sVN3hsno-LVxs83vRR6Uy1BgQJyFYFE"  # kendi bot tokeninizi yazın (tırnak içinde!)
    chat_id = "2134557057"      # kendi chat id’nizi yazın (tırnak içinde!)
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage?chat_id={chat_id}&text={message}"
    try:
        requests.get(url)
    except:
        print("Telegram mesajı gönderilemedi!")

# ================== MANUEL KATEGORİ LİSTELERİ ==================
trendyol_kategoriler = [
    "https://www.trendyol.com/kadin-x-c56",
    "https://www.trendyol.com/erkek-x-c57",
    "https://www.trendyol.com/elektronik-x-c600011"
]

hepsiburada_kategoriler = [
    "https://www.hepsiburada.com/telefonlar-c-60000100",
    "https://www.hepsiburada.com/laptop-notebook-dizustu-bilgisayarlar-c-98",
    "https://www.hepsiburada.com/televizyonlar-c-98"
]

amazon_kategoriler = [
    "https://www.amazon.com.tr/s?i=electronics&bbn=12466464031",
    "https://www.amazon.com.tr/s?i=fashion-womens",
    "https://www.amazon.com.tr/s?i=fashion-mens"
]

# ================== OTOMATİK KATEGORİ ÇEKME ==================
def trendyol_kategorileri_getir():
    url = "https://www.trendyol.com/tum-kategoriler"
    headers = {"User-Agent": "Mozilla/5.0"}
    try:
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, "html.parser")
        kategoriler = []
        for a in soup.find_all("a", href=True):
            if "-x-c" in a["href"]:
                kategoriler.append("https://www.trendyol.com" + a["href"])
        return list(set(kategoriler))
    except:
        return []

def hepsiburada_kategorileri_getir():
    url = "https://www.hepsiburada.com/tum-kategoriler"
    headers = {"User-Agent": "Mozilla/5.0"}
    try:
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, "html.parser")
        kategoriler = []
        for a in soup.find_all("a", href=True):
            if "-c-" in a["href"]:
                kategoriler.append("https://www.hepsiburada.com" + a["href"])
        return list(set(kategoriler))
    except:
        return []

def amazon_kategorileri_getir():
    url = "https://www.amazon.com.tr/gp/site-directory"
    headers = {"User-Agent": "Mozilla/5.0"}
    try:
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, "html.parser")
        kategoriler = []
        for a in soup.find_all("a", href=True):
            if "/s?" in a["href"]:
                kategoriler.append("https://www.amazon.com.tr" + a["href"])
        return list(set(kategoriler))
    except:
        return []

# ================== ÜRÜN ÇEKME FONKSİYONLARI ==================
def trendyol_urunleri_cek(url):
    headers = {"User-Agent": "Mozilla/5.0"}
    urunler = []
    try:
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, "html.parser")
        for urun in soup.find_all("div", {"class": "p-card-chldrn-cntnr"}):
            isim_tag = urun.find("span", {"class": "prdct-desc-cntnr-name"})
            fiyat_tag = urun.find("div", {"class": "prc-box-dscntd"})
            link_tag = urun.find("a", {"class": "p-card-chldrn-cntnr"})
            if isim_tag and fiyat_tag and link_tag:
                isim = isim_tag.text.strip()
                try:
                    fiyat = int(fiyat_tag.text.strip().replace("TL","").replace(".","").strip())
                except:
                    fiyat = 0
                link = "https://www.trendyol.com" + link_tag["href"]
                urunler.append({"isim": isim, "fiyat": fiyat, "link": link})
    except:
        pass
    return urunler

def hepsiburada_urunleri_cek(url):
    headers = {"User-Agent": "Mozilla/5.0"}
    urunler = []
    try:
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, "html.parser")
        for urun in soup.find_all("li", {"class": "productListContent-zAP0Y5msy8OHn5z7T_K_"}):
            isim_tag = urun.find("h3", {"type": "product-name"})
            fiyat_tag = urun.find("div", {"data-test-id": "price-current-price"})
            link_tag = urun.find("a", href=True)
            if isim_tag and fiyat_tag and link_tag:
                isim = isim_tag.text.strip()
                try:
                    fiyat = int(fiyat_tag.text.strip().replace("TL","").replace(".","").replace(",", "").strip())
                except:
                    fiyat = 0
                link = "https://www.hepsiburada.com" + link_tag["href"]
                urunler.append({"isim": isim, "fiyat": fiyat, "link": link})
    except:
        pass
    return urunler

def amazon_urunleri_cek(url):
    headers = {"User-Agent": "Mozilla/5.0"}
    urunler = []
    try:
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, "html.parser")
        for urun in soup.find_all("div", {"data-component-type": "s-search-result"}):
            isim_tag = urun.find("span", {"class": "a-text-normal"})
            fiyat_tag = urun.find("span", {"class": "a-price-whole"})
            link_tag = urun.find("a", {"class": "a-link-normal"})
            if isim_tag and fiyat_tag and link_tag:
                isim = isim_tag.text.strip()
                try:
                    fiyat = int(fiyat_tag.text.strip().replace(".", "").replace(",", "").strip())
                except:
                    fiyat = 0
                link = "https://www.amazon.com.tr" + link_tag["href"]
                urunler.append({"isim": isim, "fiyat": fiyat, "link": link})
    except:
        pass
    return urunler

# ================== ANA ÇALIŞMA ==================
if __name__ == "__main__":
    send_telegram_message("✅ Bot başlatıldı ve tüm sitelerden fiyat kontrolü yapılıyor!")

    # Siteler + fonksiyon eşleştirmesi
    siteler = [
        ("Trendyol", trendyol_kategoriler + trendyol_kategorileri_getir(), trendyol_urunleri_cek),
        ("Hepsiburada", hepsiburada_kategoriler + hepsiburada_kategorileri_getir(), hepsiburada_urunleri_cek),
        ("Amazon", amazon_kategoriler + amazon_kategorileri_getir(), amazon_urunleri_cek)
    ]

    onceki_fiyatlar = {}

    while True:
        try:
            for site_adi, kategoriler, urun_fonk in siteler:
                for url in kategoriler:
                    for urun in urun_fonk(url):
                        isim, fiyat, link = urun["isim"], urun["fiyat"], urun["link"]
                        if isim not in onceki_fiyatlar:
                            onceki_fiyatlar[isim] = fiyat
                        elif fiyat < onceki_fiyatlar[isim] and fiyat != 0:
                            send_telegram_message(f"📉 {site_adi} - Fiyat Düştü!\n{isim}\nYeni Fiyat: {fiyat} TL\n{link}")
                            onceki_fiyatlar[isim] = fiyat

            print("Kontrol tamamlandı, 1 dakika bekleniyor...")
            time.sleep(60)
        except Exception as e:
            print("Hata oluştu:", e)
            time.sleep(60)