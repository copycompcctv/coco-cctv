# Coco CCTV

Aplikasi pemantauan CCTV lintas perangkat (Android, iPhone, dan PC) dengan pendekatan **local-first** dan server tambahan yang opsional.

## Status saat ini

Fondasi PWA dan manajemen konfigurasi kamera lokal. Aplikasi belum menampilkan live video dan belum diuji dengan kamera fisik. Status kamera yang tersimpan tetap ditandai **Belum terhubung** sampai jalur streaming nyata tersedia.

## Fitur tersedia

- UI responsif graphite/charcoal dengan aksen amber/gold.
- PWA manifest, ikon, dan service worker.
- Form konfigurasi kamera: nama, host/IP, ONVIF atau RTSP, port, dan path.
- Scan Jaringan melalui helper ONVIF lokal Windows pada versi web PC.\n- Sumber awal plugin native ONVIF Android sudah ditambahkan; belum dikompilasi atau diuji pada perangkat fisik.
- Scan QR dasar pada browser yang mendukung BarcodeDetector; QR berisi alamat IP/RTSP dapat diolah.
- Pencarian Bluetooth dasar pada browser yang mendukung Web Bluetooth; belum melakukan Wi-Fi provisioning vendor.
- Tambah, edit, dan hapus konfigurasi lokal.

## Menjalankan pemindai ONVIF di Windows

1. Pastikan PC Windows dan kamera/DVR berada pada Wi-Fi/LAN yang sama.
2. Pasang Python 3 jika belum ada.
3. Unduh `coco-cctv-scanner.py` dan `Jalankan-Scanner-Windows.bat` dari repository ke folder yang sama.
4. Klik dua kali file BAT dan biarkan jendela terminal terbuka.
5. Buka Coco CCTV di browser **PC yang sama**, lalu tekan **Scan Jaringan**.
6. Jika Windows Firewall bertanya, izinkan Python pada jaringan privat. Pastikan ONVIF/discovery diaktifkan pada kamera/DVR.

Pemindai mengirim WS-Discovery ONVIF melalui UDP multicast port 3702. Layanan HTTP hanya bind ke `127.0.0.1`, tidak dibuka ke jaringan luar. Helper ini hanya dapat dipakai browser pada PC tempat helper dijalankan. Jika aplikasi dibuka dari HP/iPhone, alamat 127.0.0.1 menunjuk ke HP itu sendiri, bukan PC; pemindaian dari HP memerlukan bridge jaringan khusus.

Perangkat yang tidak mendukung ONVIF, mematikan discovery, atau berada di VLAN/jaringan tamu terisolasi mungkin tidak muncul. Tambahkan manual menggunakan IP jika diketahui.

## Catatan EZVIZ dan DVR

- Kamera EZVIZ: dukungan ONVIF/RTSP berbeda menurut model dan firmware. Periksa pengaturan LAN/local service pada aplikasi atau menu perangkat, aktifkan ONVIF/RTSP jika tersedia, dan siapkan verification/encryption code perangkat bila diminta. Tidak semua model membuka ONVIF.
- DVR/NVR: ONVIF harus diaktifkan pada menu jaringan/integrasi perangkat. Pastikan PC satu jaringan dengan DVR. Status online di aplikasi cloud tidak otomatis berarti DVR dapat ditemukan dari LAN.
- QR vendor yang hanya berisi serial/UID/cloud pairing belum dapat digunakan sebagai alamat IP. Pairing Bluetooth khusus vendor memerlukan protokol resmi dan model yang tepat.

## Keamanan

- Helper tidak meminta atau menyimpan username/password kamera.
- Jangan menyimpan URL RTSP yang memuat username/password di browser.
- Jangan meneruskan port RTSP/ONVIF kamera langsung ke internet.
- Konfigurasi localStorage hanya tersedia di browser/perangkat yang menyimpannya; belum sinkron antarperangkat.

## Belum tersedia

- Live video, RTSP authentication, dan streaming browser.
- Playback, PTZ, notifikasi, rekaman, akun, dan sinkronisasi cloud.
- Pemindaian langsung dari browser HP/iPhone (browser web tetap dibatasi; gunakan build native setelah modul platform siap).
- Pairing Bluetooth Wi-Fi vendor dan QR cloud vendor.

## Arsitektur yang dituju

- ONVIF untuk penemuan dan kontrol perangkat yang kompatibel.
- RTSP untuk sumber video; browser tidak memutar RTSP secara langsung.
- Bridge lokal seperti go2rtc dapat mengubah stream menjadi WebRTC/MSE untuk browser.
- Supabase Free dapat menyimpan akun/metadata, bukan video.
- Akses jauh dapat memakai jaringan privat seperti Tailscale; rekaman tetap di microSD atau HDD/NVR lokal.

## GitHub Pages

Buka **Settings → Pages**, pilih **Deploy from a branch**, branch `main`, folder `/(root)`, lalu simpan. PWA memerlukan HTTPS atau localhost. Cache offline menyimpan antarmuka dasar, bukan video.


## Fondasi aplikasi Android dan iPhone (Capacitor)

Repository kini menyiapkan fondasi build native dengan Vite + Capacitor:

- `package.json`: perintah build web dan sinkronisasi platform native.
- `vite.config.js`: membangun UI yang sama ke folder `dist`.
- `capacitor.config.ts`: identitas aplikasi Coco CCTV untuk Android/iOS.
- `public/`: manifest, service worker, dan ikon untuk build.

### Menyiapkan project native

Gunakan Node.js LTS. Jalankan:

```bash
npm install
npm run build
npx cap add android
npx cap add ios
npx cap sync
```

Android memerlukan Android Studio dan Android SDK. Build iOS memerlukan macOS, Xcode, dan signing Apple. Perintah `cap add ios` dijalankan di Mac, bukan iPhone/Windows.

**Status penting:** ini baru fondasi pembungkus aplikasi native, belum APK/IPA siap instal dan belum mengaktifkan pemindaian ONVIF native. Tombol scan pada versi web masih memakai batasan browser dan helper Windows yang dijelaskan di atas. Sumber awal pemindai Android sudah ditambahkan pada folder `native/android/`; UI native sudah diarahkan ke plugin tersebut. Kode belum dikompilasi atau diuji dengan kamera fisik. iOS masih berupa placeholder aman dan belum melakukan pemindaian multicast. Pada iOS, pemindaian multicast memerlukan entitlement/izin Apple yang sesuai; dukungan ini tidak boleh diasumsikan otomatis tersedia.

Rincian tahapan dan batasan teknis ada di [NATIVE-APP-ROADMAP.md](./NATIVE-APP-ROADMAP.md).
\n\n## Source pemindai native\n\nLihat folder `native/` untuk sumber awal plugin ONVIF Android, placeholder iOS, permission, dan petunjuk integrasi: [native/README.md](./native/README.md). Tombol Scan Jaringan pada build Capacitor akan memanggil plugin native; versi browser tetap menggunakan helper Windows (PC) atau menampilkan keterangan bahwa pemindaian native membutuhkan aplikasi terpasang.\n