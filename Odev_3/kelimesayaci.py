# Buyuk/kucuk harf duyarliligi kapali tutuldu cunku ayni kelimenin farkli yazimlarini tek sayida toplamak istedim
# Ornegin "Kod" ve "kod" ayni kelime sayilsin diye metni kucuk harfe ceviriyorum

def metni_temizle_ve_bol(metin):
    noktalama = ".,!?;:\"'()-[]{}…/\\|@#$%^&*+=~`<>" # kelimelerin basindaki ve sonundaki isaretler icin liste
    temiz_kelimeler = [] # ayiklanan kelimeleri buraya ekleyecegim
    for parca in metin.lower().split(): # once kucuk harfe cevirip bosluklardan boluyorum
        kelime = parca.strip(noktalama) # kenarlardaki noktalama isaretlerini atiyorum
        if kelime: # tamamen noktalama olan parcalar bos kalirsa listeye girmez
            temiz_kelimeler.append(kelime) # temiz kelimeyi listeye aliyorum
    return temiz_kelimeler # hazir listeyi geri donduruyorum

def toplam_karakter_sayisi_fonksiyonu(metin):
    sayac = 0 # karakterleri saymak icin baslangic degeri
    for karakter in metin: # bosluklar dahil tum karakterleri geziyorum
        sayac += 1 # her karakterde sayaci 1 artiriyorum
    return sayac # toplam karakter sayisini veriyorum

def toplam_kelime_sayisi_fonksiyonu(kelimeler):
    return len(kelimeler) # temizlenmis kelimelerin kac tane oldugunu donduruyorum

def en_uzun_kelime(kelimeler):
    if not kelimeler: # hic kelime yoksa bos liste hatasi vermesin
        return 0 # bos giriste uzunluk 0 olur
    en_uzun = 0 # simdiye kadar gordugum en uzun kelime boyu
    for kelime in kelimeler: # listedeki kelimelere bakiyorum
        if len(kelime) > en_uzun: # daha uzun bir kelime bulursam
            en_uzun = len(kelime) # en uzun degerini guncelliyorum
    return en_uzun # en uzun kelimenin harf sayisini donduruyorum

def kelime_tekrar_sayisi(kelimeler):
    tekrarlar = {} # kelimeler ve kac kez gectikleri icin sozluk
    for kelime in kelimeler: # kelimeler uzerinde donuyorum
        if kelime in tekrarlar: # daha once eklenmisse
            tekrarlar[kelime] += 1 # sayisini 1 artiriyorum
        else: # ilk kez karsilasiyorsam
            tekrarlar[kelime] = 1 # 1 olarak kaydediyorum
    return tekrarlar # frekans sozlugunu donduruyorum

kullanici_metni = input("Bir cumle veya paragraf girin: ") # kullanicidan metni aliyorum
kelime_listesi = metni_temizle_ve_bol(kullanici_metni) # metni temizleyip kelimelere ayiriyorum

karakter_sayisi = toplam_karakter_sayisi_fonksiyonu(kullanici_metni) # toplam karakteri hesapliyorum
kelime_sayisi = toplam_kelime_sayisi_fonksiyonu(kelime_listesi) # toplam kelimeyi hesapliyorum
en_uzun_uzunluk = en_uzun_kelime(kelime_listesi) # en uzun kelime uzunlugunu aliyorum
frekanslar = kelime_tekrar_sayisi(kelime_listesi) # kelime tekrarlarini buluyorum

print("\n--- Sonuclar ---") # cikti basligi
print(f"Toplam kelime sayisi: {kelime_sayisi}") # kelime sayisini yazdiriyorum
print(f"Toplam karakter sayisi (bosluklar dahil): {karakter_sayisi}") # karakter sayisini yazdiriyorum
print(f"En uzun kelimenin uzunlugu: {en_uzun_uzunluk}") # en uzun kelime boyunu yazdiriyorum
print("Kelime tekrar sayilari:") # tekrar listesi basligi
for kelime, adet in frekanslar.items(): # sozlukteki her cifti geziyorum
    print(f"  - {kelime}: {adet}") # kelimeyi ve kac kez gectigini ekrana basiyorum