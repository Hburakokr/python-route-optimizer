from dijkstra import dijkstra
from bfs import bfs

print("===== ROTA OPTİMİZASYON SİSTEMİ =====")


# DURAK SAYISI
try:
    durak_sayisi = int(input("Kaç durak olacak? "))

except ValueError:
    print("Hata: Durak sayısı tam sayı olmalıdır!")
    exit()

if durak_sayisi < 2:
    print("Hata: En az 2 durak olmalıdır!")
    exit()


graf = {}


# DURAKLARI OLUŞTUR
for i in range(durak_sayisi):
    durak = input(f"{i + 1}. durağın adı: ").strip().upper()

    if durak in graf:
        print("Bu durak zaten eklenmiş!")
        exit()

    graf[durak] = {}


# BAĞLANTI SAYISI
try:
    baglanti_sayisi = int(input("Kaç bağlantı olacak? "))

except ValueError:
    print("Hata: Bağlantı sayısı tam sayı olmalıdır!")
    exit()

if baglanti_sayisi < 1:
    print("Hata: En az 1 bağlantı olmalıdır!")
    exit()


# BAĞLANTILARI OLUŞTUR
for i in range(baglanti_sayisi):
    print(f"\n{i + 1}. bağlantı")

    baslangic = input("İlk durak: ").strip().upper()
    varis = input("İkinci durak: ").strip().upper()

    if baslangic not in graf or varis not in graf:
        print("Hata: Bağlantı kurmak istediğiniz durak mevcut değil!")
        exit()

    if baslangic == varis:
        print("Hata: Bir durak kendisine bağlanamaz!")
        exit()

    if varis in graf[baslangic]:
        print("Hata: Bu iki durak arasında zaten bağlantı var!")
        exit()

    try:
        ucret = int(input("Ücret (TL): "))
        sure = int(input("Süre (dakika): "))

    except ValueError:
        print("Hata: Ücret ve süre sayısal olmalıdır!")
        exit()

    if ucret < 0 or sure < 0:
        print("Hata: Ücret ve süre negatif olamaz!")
        exit()

    ulasim_turu = input(
        "Ulaşım türü (Otobüs/Metro/Tramvay): "
    ).strip().lower()

    if ulasim_turu not in ["otobüs", "metro", "tramvay"]:
        print("Hata: Geçersiz ulaşım türü!")
        exit()

    graf[baslangic][varis] = {
        "ucret": ucret,
        "sure": sure,
        "ulasim": ulasim_turu
    }

    graf[varis][baslangic] = {
        "ucret": ucret,
        "sure": sure,
        "ulasim": ulasim_turu
    }

# BAĞLANTISIZ DURAK KONTROLÜ
for durak in graf:
    if not graf[durak]:
        print("Hata:", durak, "durağının hiçbir bağlantısı yok!")
        exit()

# ROTA DETAYLARI
def rota_detaylari_hesapla(rota, graf):
    durak_sayisi = len(rota)

    ulasimlar = rota_ulasim_turleri_hesapla(rota, graf)

    aktarma_sayisi = 0

    for i in range(len(ulasimlar) - 1):
        if ulasimlar[i] != ulasimlar[i + 1]:
            aktarma_sayisi += 1

    return durak_sayisi, aktarma_sayisi


# ROTA ÜCRETİ
def rota_ucreti_hesapla(rota, graf):
    toplam_ucret = 0

    for i in range(len(rota) - 1):
        baslangic = rota[i]
        varis = rota[i + 1]

        toplam_ucret += graf[baslangic][varis]["ucret"]

    return toplam_ucret


# ROTA SÜRESİ
def rota_suresi_hesapla(rota, graf):
    toplam_sure = 0

    for i in range(len(rota) - 1):
        baslangic = rota[i]
        varis = rota[i + 1]

        toplam_sure += graf[baslangic][varis]["sure"]

    return toplam_sure


# ULAŞIM TÜRLERİ
def rota_ulasim_turleri_hesapla(rota, graf):
    ulasim_turleri = []

    for i in range(len(rota) - 1):
        baslangic = rota[i]
        varis = rota[i + 1]

        ulasim = graf[baslangic][varis]["ulasim"]
        ulasim_turleri.append(ulasim)

    return ulasim_turleri


# BAŞLANGIÇ VE VARIŞ
baslangic = input("\nNereden başlayacaksınız? ").strip().upper()
varis = input("Nereye gideceksiniz? ").strip().upper()

if baslangic not in graf or varis not in graf:
    print("Hata: Girdiğiniz duraklardan biri mevcut değil.")
    exit()

if baslangic == varis:
    print("Hata: Başlangıç ve varış durakları farklı olmalıdır!")
    exit()


# KULLANICI TERCİHİ
print("\nRota tercihiniz nedir?")
print("1 - En ekonomik")
print("2 - En hızlı")
print("3 - En az aktarmalı")

tercih = input("Seçiminiz (1/2/3): ")
if tercih not in ["1", "2", "3"]:
    print("Hata: Geçersiz tercih! 1, 2 veya 3 seçmelisiniz.")
    exit()


# ALGORİTMALARI ÇALIŞTIR
ekonomik_rotalar, ekonomik_ucret = dijkstra(
    graf, baslangic, varis, "ucret"
)

hizli_rotalar, en_kisa_sure = dijkstra(
    graf, baslangic, varis, "sure"
)

aktarmasiz_rotalar = bfs(graf, baslangic, varis)
print("BFS TEST:", aktarmasiz_rotalar)
if not ekonomik_rotalar and not hizli_rotalar and not aktarmasiz_rotalar:
    print("Hata: Bu iki durak arasında ulaşım rotası bulunamadı!")
    exit()

def rota_bilgilerini_getir(rota, graf):
    ucret, sure, durak, aktarma = rota_bilgilerini_getir(rota, graf)

    return ucret, sure, durak, aktarma

def rotalari_yazdir(rotalar, graf):
    print(f"{len(rotalar)} alternatif rota bulundu.")

    if not rotalar:
        print("Uygun rota bulunamadı.")
        return

    for i, rota in enumerate(rotalar, start=1):
        ucret, sure, durak, aktarma = rota_bilgilerini_getir(rota, graf)

        print(f"\n{i}) {' -> '.join(rota)}")
        print(f"   {ucret} TL | {sure} dk | {durak} durak | {aktarma} aktarma")

# SONUÇLAR
print("\n========== ROTA SONUÇLARI ==========")
print("Başlangıç:", baslangic)
print("Varış:", varis)

print("\n--- EN EKONOMİK ---")
rotalari_yazdir(ekonomik_rotalar, graf)

print("\n--- EN HIZLI ---")
rotalari_yazdir(hizli_rotalar, graf)

print("\n--- EN AZ AKTARMALI ---")
rotalari_yazdir(aktarmasiz_rotalar, graf)


# KULLANICI TERCİHİNE GÖRE ÖNERİ
if tercih == "1":
    secilen_rotalar = ekonomik_rotalar
    tercih_adi = "En ekonomik"

elif tercih == "2":
    secilen_rotalar = hizli_rotalar
    tercih_adi = "En hızlı"

else:
    secilen_rotalar = aktarmasiz_rotalar
    tercih_adi = "En az aktarmalı"


print("\n========== SİZE ÖNERİLEN ROTA ==========")
print("Tercihiniz:", tercih_adi)

if tercih == "1":
    print("Bu rota en düşük ücrete sahip.")

elif tercih == "2":
    print("Bu rota en kısa sürede ulaştırır.")

else:
    print("Bu rota en az aktarma gerektirir.")

if secilen_rotalar:
    rota = secilen_rotalar[0]

    ucret = rota_ucreti_hesapla(rota, graf)
    sure = rota_suresi_hesapla(rota, graf)
    durak, aktarma = rota_detaylari_hesapla(rota, graf)

    print("\nÖnerilen:", " -> ".join(rota))
    print(f"Ücret: {ucret} TL")
    print(f"Süre: {sure} dakika")
    print(f"Aktarma: {aktarma}")

else:
    print("Uygun rota bulunamadı.")

print("\n========================================")

        
