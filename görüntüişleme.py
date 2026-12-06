import time #geçen süreyi ölçmek için eklemem lazım
from collections import deque #Maksimum uzunluğu belirlenebilen liste. Dolunca yeni eleman eklenirken en eskisini otomatik siler.

import cv2 #kodun belkemği görüntü işleme kütüphanesi

CAMERA_INDEX = 0          # Kullanılacak kamera.Kamera numarası sıfırsa bilgisayarın daahili kamerasıdır.
TRAIL_LENGTH = 60         # Hareket izinde tutulacak son merkez nokta sayısı.ödevde 60 yazdığı için 60.
LOST_TOLERANCE = 0.5      # Yüz 0.5 saniye görünmezse sayaç sıfırlanır 
FONT = cv2.FONT_HERSHEY_SIMPLEX


def main():
    # Haar cascade yüz tespit modeli (OpenCV ile birlikte gelir)
    cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    face_cascade = cv2.CascadeClassifier(cascade_path)
    if face_cascade.empty():
        raise RuntimeError(f"Cascade dosyası yüklenemedi: {cascade_path}")

    cap = cv2.VideoCapture(CAMERA_INDEX)#video değişkeni oluşturdum ve oluşturamadığı durumda kodu sonlandıran satır ekledim.
    if not cap.isOpened():
        raise RuntimeError("Kamera / video açılamadı.")

    trail = deque(maxlen=TRAIL_LENGTH)  # son 60 merkez noktası TRAIL_LENGHT 60 demiştik
    detect_start = None                 # yüzün ilk tespit edildiği an
    last_seen = None                    # yüzün en son görüldüğü an

    while True: #kameranın açılabildiği senaryoda sonsuz döngüye giip sonsuz fotoğraf döndürmesini istiyorum
        ok, frame = cap.read()
        if not ok:
            break

        frame = cv2.flip(frame, 1)  # ayna görüntüsü (kamera için daha doğal)
        h_frame, w_frame = frame.shape[:2]
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        faces = face_cascade.detectMultiScale(
            gray, scaleFactor=1.1, minNeighbors=5, minSize=(80, 80)
        )
        now = time.time() #anlık zamanı ölç
        center_text = "Merkez: -"

        if len(faces) > 0:
            # Birden fazla yüz varsa en büyüğünü takip et
            x, y, w, h = max(faces, key=lambda f: f[2] * f[3])
            cx, cy = x + w // 2, y + h // 2

            # Sayaç: yüz ilk kez tespit edildiyse başlat
            if detect_start is None:
                detect_start = now
            last_seen = now

            trail.append((cx, cy))

            # Bounding box ve merkez noktası
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.circle(frame, (cx, cy), 4, (0, 0, 255), -1)
            center_text = f"Merkez: ({cx}, {cy})"

        else:
            # Yüz kaybolduysa kısa titremeleri tolere ederek sayacı ve izi sıfırla
            if last_seen is not None and (now - last_seen) > LOST_TOLERANCE:
                detect_start = None
                last_seen = None
                trail.clear()

        # Son 60 merkez noktayı çizgilerle birleştir (eski noktalar daha ince)
        pts = list(trail)
        for i in range(1, len(pts)):
            thickness = max(1, int(3 * i / len(pts)))
            cv2.line(frame, pts[i - 1], pts[i], (0, 255, 255), thickness)

        # Sol üst: merkez koordinatları
        cv2.putText(frame, center_text, (10, 30), FONT, 0.7, (0, 255, 0), 2)

        # Sağ üst: yüzün kaç saniyedir tespit edildiği
        elapsed = (now - detect_start) if detect_start is not None else 0.0
        timer_text = f"Sure: {elapsed:.1f} sn"
        (tw, _), _ = cv2.getTextSize(timer_text, FONT, 0.7, 2)
        cv2.putText(frame, timer_text, (w_frame - tw - 10, 30), FONT, 0.7, (255, 200, 0), 2)

        cv2.imshow("Yuz Takibi (cikmak icin q)", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
#opencv öğrendiğim temel fonksiyonlar(imshow imread gibi çok temel olanları yazma gereği duymadım)
#videocapture = Kamerayı veya video dosyasını açar ve bir "yakalayıcı" nesnesi döndürür.
#isopened() bool değeri döndürür kemaeranın açılıp açılmadığına bakar.
#.read() Kaynaktan bir sonraki kareyi okur. (ok, frame) ikilisini döndürür. ok okumanın başarılı olup olmadığını, frame görüntüyü verir. Video bitince veya kamera koparsa ok False olur.
#.release() Kamerayı veya dosyayı serbest bırakır. Çağrılmazsa kamera başka programlarda "kullanımda" görünebilir.
#cv2.flip(görüntü, flipCode) Görüntüyü çevirir. 1 yatay (ayna), 0 dikey, -1 hem yatay hem dikey çevirir. Kodda ayna görüntüsü için 1 kullandım.
#cv2.cvtColor(görüntü, dönüşüm_kodu) Renk uzayını dönüştürür. Kodda cv2.COLOR_BGR2GRAY ile renkli görüntü gri tonlamaya çevirdim. OpenCV renkli görüntüleri RGB değil BGR sırasıyla tutar, bu yüzden kodun adı BGR2GRAY'dir.
#cv2.data.haarcascades bu bir fonksiyon değil databasedir.
#cv2.CascadeClassifier(xml_yolu)Haar cascade modelini XML dosyasından yükler. Haar cascade, görüntüdeki küçük açık ve koyu bölge desenlerine (göz çevresi koyu, yanaklar açık gibi) bakan ve bunları ardışık eleme aşamalarından geçirerek yüz olup olmadığına karar veren klasik bir yöntemdir.
#cv2.waitKey(ms)Belirtilen milsaniye boyunca bir tuşa basılmasını bekler ve basılan tuşun kodunu döndürür, basılmazsa -1 verir
#cv2.destroyAllWindows()Açık tüm OpenCV pencerelerini kapatır.
    