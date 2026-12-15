# Coco CCTV

Aplikasi pemantauan CCTV lintas perangkat (Android, iPhone, dan PC) dengan pendekatan **local-first** dan server tambahan yang opsional.

## Status saat ini

**Tahap fondasi PWA + manajemen konfigurasi kamera lokal.** Aplikasi belum menampilkan live video dan belum menguji koneksi kamera fisik. Status kamera yang tersimpan ditandai **Belum terhubung** secara jujur, bukan status online palsu.

## Fitur yang sudah tersedia

- UI responsif dengan tema graphite/charcoal dan amber/gold.
- Manifest PWA, ikon aplikasi, dan service worker untuk cache antarmuka.
- Form konfigurasi kamera: nama, host/IP, metode ONVIF atau RTSP, port, dan path stream.
- Tombol **Scan Jaringan** untuk menemukan perangkat ONVIF melalui program pendamping lokal di PC.
- Hasil penemuan ONVIF dapat dipilih untuk disimpan sebagai konfigurasi kamera.
- Tambah, edit, dan hapus konfigurasi kamera.
- Konfigurasi disimpan di penyimpanan lokal browser perangkat (localStorage).
- Password kamera tidak diminta dan tidak disimpan pada tahap ini.

**Penting:** konfigurasi localStorage hanya tersedia pada browser/perangkat yang menyimpannya. Ini belum sinkron antar HP dan PC. Jangan memasukkan URL RTSP yang memuat username/password ke perangkat bersama.

## Belum tersedia

- Live streaming dan pengujian RTSP. Pemindaian ONVIF tersedia melalui helper PC, tetapi belum diuji dengan kamera fisik.
- Login, sinkronisasi cloud, serta pengelolaan multi-pengguna.
- Playback, PTZ, notifikasi, dan rekaman.
- Akses jarak jauh.

## Cara menggunakan Scan Jaringan (Windows)

1. Pastikan PC dan kamera berada pada jaringan Wi-Fi/LAN yang sama.
2. Pasang Python 3 di Windows jika belum tersedia.
3. Unduh file `coco-cctv-scanner.py` dan `Jalankan-Scanner-Windows.bat` dari repository.
4. Klik dua kali `Jalankan-Scanner-Windows.bat`. Biarkan jendela terminal tetap terbuka.
5. Buka Coco CCTV pada browser PC yang sama, tekan **Scan Jaringan**, lalu tambahkan perangkat yang ditemukan.
6. Jika Windows Firewall bertanya, izinkan Python pada jaringan privat. Pastikan ONVIF di kamera aktif.

Pemindai melakukan WS-Discovery ONVIF melalui UDP multicast port 3702. Helper hanya bind ke `127.0.0.1` (PC itu sendiri), tidak membuka layanan scanner ke LAN. Browser HP/iPhone tidak dapat memakai helper `127.0.0.1` di PC; untuk pemindaian dari HP diperlukan pendamping jaringan yang aman pada tahap lanjutan. Kamera non-ONVIF atau perangkat yang mematikan discovery mungkin tidak muncul dan harus ditambahkan manual.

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
