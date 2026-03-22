# 🚀 PyScanner: High-Speed Multi-Threaded Port Scanner

Siber güvenlik keşif (reconnaissance) aşamaları için Python ile geliştirilmiş, yüksek hızlı ve çok iş parçacıklı (multi-threaded) bir port tarayıcı. 

Bu araç, hedef sistemlerdeki açık portları tespit etmenin yanı sıra, çalışan servislerin bilgisini de (Banner Grabbing) yakalayarak analiz sürecini hızlandırır.

## ✨ Öne Çıkan Özellikler
* **Yüksek Hız (Multi-threading):** Aynı anda 100+ portu tarayarak saniyeler içinde sonuç üretir.
* **Banner Grabbing (Servis Keşfi):** Sadece portun açık olduğunu söylemekle kalmaz, HTTP/SSH/FTP gibi hangi servisin çalıştığını anlamak için yanıtları okur.
* **Akıllı Hata Yönetimi:** Geçersiz domain girişlerinde ve zaman aşımı (timeout) durumlarında programın çökmesini engeller.
* **Kullanıcı Dostu Çıktı:** Renklendirilmiş terminal tasarımı ile sonuçların kolayca okunmasını sağlar.

## 🛠️ Kurulum ve Kullanım

Projeyi kendi bilgisayarınıza klonlayıp hemen kullanmaya başlayabilirsiniz. Herhangi bir harici kütüphane gerektirmez (Standart Python kütüphaneleri kullanılmıştır).

1. Repoyu klonlayın:
```bash
git clone [https://github.com/emirhanozenturk/PyScanner.git](https://github.com/emirhanozenturk/PyScanner.git)