# Coco CCTV

Aplikasi pemantauan CCTV lintas perangkat (Android, iPhone, dan PC) dengan pendekatan **local-first** dan server tambahan yang opsional.

## Status saat ini

**Tahap fondasi PWA + manajemen konfigurasi kamera lokal.** Aplikasi belum menampilkan live video dan belum menguji koneksi kamera fisik. Status kamera yang tersimpan ditandai **Belum terhubung** secara jujur, bukan status online palsu.

## Fitur yang sudah tersedia

- UI responsif dengan tema graphite/charcoal dan amber/gold.
- Manifest PWA, ikon aplikasi, dan service worker untuk cache antarmuka.
- Form konfigurasi kamera: nama, host/IP, metode ONVIF atau RTSP, port, dan path stream.
- Tambah, edit, dan hapus konfigurasi kamera.
- Konfigurasi disimpan di penyimpanan lokal browser perangkat (localStorage).
- Password kamera tidak diminta dan tidak disimpan pada tahap ini.

**Penting:** konfigurasi localStorage hanya tersedia pada browser/perangkat yang menyimpannya. Ini belum sinkron antar HP dan PC. Jangan memasukkan URL RTSP yang memuat username/password ke perangkat bersama.

## Belum tersedia

- Live streaming, penemuan ONVIF otomatis, dan pengujian RTSP.
- Login, sinkronisasi cloud, serta pengelolaan multi-pengguna.
- Playback, PTZ, notifikasi, dan rekaman.
- Akses jarak jauh.

## Arsitektur yang dituju

- PWA responsif untuk Android, iPhone, dan desktop.
- Koneksi lokal sebagai jalur dasar.
- ONVIF untuk penemuan/perangkat yang kompatibel; RTSP untuk sumber video.
- Browser tidak memutar RTSP secara langsung. Integrasi streaming browser kemungkinan membutuhkan bridge lokal seperti go2rtc dan protokol WebRTC/MSE.
- Supabase Free dapat digunakan untuk akun dan metadata konfigurasi, bukan penyimpanan video.
- Akses jarak jauh dapat menggunakan jaringan privat seperti Tailscale; tidak wajib untuk penggunaan lokal.
- Rekaman sebaiknya disimpan di microSD kamera atau HDD/NVR lokal.

## Tahapan berikutnya

1. Uji kompatibilitas kamera fisik (ONVIF/RTSP).
2. Siapkan bridge streaming lokal dan tampilan live video.
3. Tambahkan sinkronisasi konfigurasi dan akun bila diperlukan.
4. Tambahkan akses jarak jauh yang aman.
5. Playback, PTZ, snapshot, notifikasi, dan rekaman sesuai dukungan perangkat.

## Publikasi GitHub Pages

Buka **Settings → Pages**, pilih **Deploy from a branch**, branch `main`, folder `/(root)`, lalu simpan. Setelah deployment selesai, buka URL Pages yang ditampilkan GitHub.

PWA dan service worker memerlukan HTTPS atau localhost. Cache offline hanya menyimpan antarmuka dasar, bukan video kamera.

## Prinsip desain

Graphite/charcoal dengan aksen amber/gold. Tidak menggunakan aksen biru maupun teal.
