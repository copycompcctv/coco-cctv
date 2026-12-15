# Coco CCTV — Native App Roadmap

## Goal
Keep one shared Coco CCTV interface for Android, iPhone, and desktop web. Mobile apps should discover compatible cameras directly from the phone on the same LAN, without requiring a Windows PC helper.

## Current foundation
- Existing responsive web UI remains the shared UI.
- Vite builds the web shell into `dist/`.
- Capacitor config identifies the Android/iOS application as `id.copycomputer.cococctv`.
- Existing GitHub Pages PWA remains the desktop/browser fallback.
- No native platform folders, APK, or IPA have been generated in this repository yet.

## Native discovery design
1. Android module: implement ONVIF WS-Discovery using UDP multicast on port 3702, with multicast lock and local-network permissions. Parse ProbeMatches and return device name, address, and XAddr to the UI. Do not collect or persist camera credentials during discovery.
2. iOS module: implement a native discovery bridge with Network.framework and the required local-network privacy description. UDP multicast/broadcast behavior requires the appropriate Apple multicast networking entitlement and approval where applicable. If entitlement is unavailable, provide a clearly labeled fallback (manual IP entry and supported Bonjour discovery); never claim full ONVIF scan works.
3. Shared Capacitor plugin API: `discoverOnvif({ timeoutMs })` returns discovered device metadata only. UI must show permission-denied, unsupported, timeout, and empty-result states separately.
4. Add-device flow: user explicitly selects a result, reviews IP/XAddr, then saves it. Credentials are entered separately and stored only in an appropriate secure store in a later security-reviewed step.
5. Live video is a separate milestone. Browser does not play RTSP directly; evaluate a local WebRTC bridge such as go2rtc. Do not expose camera ports or credentials to the public internet.

## Device and vendor constraints
- ONVIF discovery only finds devices that support and enable ONVIF WS-Discovery on the same reachable LAN/VLAN.
- EZVIZ compatibility varies by exact model, firmware, and local-service settings. Cloud-online status does not prove local ONVIF availability.
- DVR/NVR cloud connectivity does not prove ONVIF is enabled or reachable locally.
- Vendor QR/UID and Bluetooth Wi-Fi provisioning are proprietary integrations; do not treat every QR or Bluetooth device as an ONVIF camera.

## Build prerequisites
- Node.js LTS and npm for web build/Capacitor sync.
- Android Studio + Android SDK for Android builds.
- macOS + Xcode + Apple signing for iOS builds.
- Physical Android and iPhone testing on the same Wi-Fi as supported ONVIF camera/DVR hardware.

## Acceptance criteria
- User can start a scan from the phone app itself; no PC helper is required for the native scan path.
- Permission is requested in context and explained in Indonesian.
- Scan results show name, IP, and ONVIF endpoint when available; duplicates are handled.
- Unsupported models and denied permissions are reported honestly.
- No RTSP password is placed in localStorage, logs, QR alerts, or public URLs.
- Android and iOS results are validated separately on real hardware before feature is labeled ready.
