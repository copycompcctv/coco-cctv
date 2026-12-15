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

## PWA tahap awal

Repository sekarang memiliki:
- `manifest.webmanifest` untuk identitas dan mode aplikasi.
- `sw.js` untuk cache app shell agar halaman dasar dapat dibuka kembali saat offline setelah kunjungan online pertama.
- `icon.svg` sebagai ikon aplikasi/favikon.
- Metadata web-app untuk pengalaman pemasangan di perangkat seluler.

Catatan: cache offline ini hanya menyimpan antarmuka dasar, bukan video kamera. Dukungan ikon layar utama iOS dapat berbeda menurut versi Safari/perangkat; aset PNG khusus iOS masih dapat ditambahkan kemudian.

## Publikasi melalui GitHub Pages

Untuk menampilkan aplikasi sebagai situs:
1. Buka **Settings → Pages** pada repository.
2. Pada **Build and deployment**, pilih **Deploy from a branch**.
3. Pilih branch `main` dan folder `/ (root)`, lalu simpan.
4. Tunggu proses publikasi selesai; GitHub akan menampilkan URL Pages pada bagian Pages.

PWA dan service worker memerlukan HTTPS atau localhost. URL GitHub Pages menggunakan HTTPS.
