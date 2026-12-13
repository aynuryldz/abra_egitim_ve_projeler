# Kümelerle Temel İşlemler Projesi

## Projenin Amacı

Bu proje, JSON dosyasından alınan iki sayı listesinin kümelere dönüştürülmesini, temel küme işlemlerinin gerçekleştirilmesini ve işlem sürelerinin hesaplanmasını amaçlamaktadır.

## Projenin Özellikleri

- Kullanıcıdan JSON dosyasının adının alınması
- JSON dosyasındaki listelerin okunması
- Listelerin kümelere dönüştürülmesi
- Birleşim ve kesişim işlemlerinin gerçekleştirilmesi
- A-B ve B-A fark işlemlerinin gerçekleştirilmesi
- Her işlemin çalışma süresinin ayrı ayrı ölçülmesi
- Sonuçların JSON dosyasına kaydedilmesi
- Temel hata ve veri kontrollerinin yapılması

## Kullanılan Teknolojiler

- Python
- JSON modülü
- Time modülü

## Dosya Yapısı

- `main.py`: Projenin ana Python kodu.
- `veriler.json`: İşlem yapılacak sayı listeleri.
- `sonuclar.json`: İşlem sonuçları ve çalışma süreleri.
- `README.md`: Proje açıklaması.

## Projenin Çalıştırılması

Terminal üzerinden proje klasörüne gidilir ve aşağıdaki komut çalıştırılır:

`python main.py`

Program dosya adı istediğinde `veriler.json` yazılır.

Küme işlemlerinin sonuçları terminalde görüntülenir ve işlem süreleriyle birlikte `sonuclar.json` dosyasına kaydedilir.

İşlem süreleri saniye cinsinden ölçülmektedir ve her çalıştırmada farklılık gösterebilir.

Projeyi çalıştırmak için ek bir kütüphane kurulmasına gerek yoktur.