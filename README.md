# Coco CCTV

Aplikasi pemantauan CCTV lintas perangkat (Android, iPhone, dan PC) dengan pendekatan **local-first** dan server tambahan yang opsional.

## Status saat ini

**Prototype UI** — belum terhubung ke kamera fisik, RTSP/ONVIF, server streaming, login, database, rekaman, atau notifikasi nyata. Kartu kamera dan status di dashboard masih data demo.

## Arah arsitektur

- PWA responsif untuk Android, iPhone, dan desktop.
- Koneksi lokal sebagai jalur dasar.
- ONVIF untuk penemuan/perangkat yang kompatibel; RTSP untuk sumber video.
- Browser tidak memutar RTSP secara langsung. Integrasi streaming browser kemungkinan membutuhkan bridge lokal seperti go2rtc dan protokol WebRTC/MSE.
- Supabase Free direncanakan hanya untuk akun dan metadata konfigurasi, bukan penyimpanan video.
- Akses jarak jauh dapat menggunakan jaringan privat seperti Tailscale; tidak wajib untuk penggunaan lokal.
- Rekaman sebaiknya disimpan di microSD kamera atau HDD/NVR lokal.

## Tahapan

1. Fondasi PWA, navigasi, dan UI.
2. Uji kompatibilitas ONVIF/RTSP dengan kamera nyata.
3. Streaming lokal melalui bridge bila dibutuhkan.
4. Akses jarak jauh yang aman.
5. Playback, PTZ, snapshot, notifikasi, dan rekaman sesuai dukungan perangkat.

## Jalankan prototype

Buka `index.html` di browser. Data yang tampil hanya simulasi.

## Prinsip desain

Graphite/charcoal dengan aksen amber/gold. Tidak menggunakan aksen biru maupun teal.