class Hesap:  # Banka hesabını temsil eden sınıf
    def __init__(self, hesap_sahibi, hesap_no, bakiye=0):  # Nesne oluşturulurken çalışan yapıcı metot
        self.hesap_sahibi = hesap_sahibi  # Hesap sahibinin adını tutar
        self.hesap_no = hesap_no  # Hesap numarasını tutar
        self.bakiye = bakiye  # Başlangıç bakiyesini tutar (varsayılan 0)

    def para_yatir(self, miktar):  # Hesaba para yatırma fonksiyonu
        if miktar > 0:  # Yatırılan tutar pozitif mi kontrolü
            self.bakiye += miktar  # Bakiyeyi yatırılan tutar kadar artırır
            print(f"{miktar} TL yatirildi. Güncel bakiye: {self.bakiye} TL")  # Yeni bakiyeyi ekrana yazar
        else:  # 0 veya negatif tutar girilirse
            print("Geçersiz tutar.")  # Uyarı mesajı verir

    def para_cek(self, miktar):  # Hesaptan para çekme fonksiyonu
        if miktar <= 0:  # Tutarı sıfır veya negatifse kontrolü
            print("Geçersiz tutar.")  # Uyarı mesajı verir
        elif miktar > self.bakiye:  # Bakiyeden fazla tutar istenirse kontrolü
            print("Yetersiz bakiye.")  # Bakiye yetersiz uyarısı verir
        else:  # Çekim yapılabiliyorsa
            self.bakiye -= miktar  # Bakiyeden çekilen tutarı düşer
            print(f"{miktar} TL çekildi. Kalan bakiye: {self.bakiye} TL")  # Kalan bakiyeyi ekrana yazar

    def bakiye_goruntule(self):  # Hesap bilgilerini ve bakiyeyi gösteren fonksiyon
        print(f"Hesap Sahibi: {self.hesap_sahibi} | Hesap No: {self.hesap_no} | Bakiye: {self.bakiye} TL")  # Bilgileri tek satırda yazdırır


sahip = input("Ad soyad: ")  # Kullanıcıdan hesap sahibinin adını alır
no = input("Hesap numarasi: ")  # Kullanıcıdan hesap numarasını alır
ilk_bakiye = float(input("Başlangiç bakiyesi: "))  # Başlangıç bakiyesini ondalıklı sayıya çevirir

hesap = Hesap(sahip, no, ilk_bakiye)  # Girilen bilgilerle Hesap nesnesi oluşturur

while True:  # Kullanıcı çıkış yapana kadar menüyü tekrarlar
    print("\n1- Bakiye Görüntüle")  # 1. menü seçeneği
    print("2- Para Yatir")  # 2. menü seçeneği
    print("3- Para Çek")  # 3. menü seçeneği
    print("4- Çikiş")  # 4. menü seçeneği
    secim = input("Seçiminiz: ")  # Kullanıcının menü seçimini alır

    if secim == "1":  # Bakiye görüntüleme seçildiyse
        hesap.bakiye_goruntule()  # Bakiye görüntüleme metodunu çağırır
    elif secim == "2":  # Para yatırma seçildiyse
        tutar = float(input("Yatirilacak tutar: "))  # Yatırılacak tutarı sayı olarak alır
        hesap.para_yatir(tutar)  # Para yatırma metodunu çalıştırır
    elif secim == "3":  # Para çekme seçildiyse
        tutar = float(input("Çekilecek tutar: "))  # Çekilecek tutarı sayı olarak alır
        hesap.para_cek(tutar)  # Para çekme metodunu çalıştırır
    elif secim == "4":  # Çıkış seçildiyse
        print("Çikiş yapiliyor.")  # Çıkış mesajını yazdırır
        break  # while döngüsünü sonlandırır
    else:  # Menüde olmayan bir değer girilirse
        print("Hatali seçim.")  # Hata mesajı verir