# Native discovery source

## Android
Copy/merge the Java sources into the generated Capacitor Android project:
- `native/android/app/src/main/java/id/copycomputer/cococctv/MainActivity.java`
- `native/android/app/src/main/java/id/copycomputer/cococctv/CocoDiscoveryPlugin.java`

Merge permissions from `native/android/app/src/main/AndroidManifest.xml` into the generated app manifest, preserving its existing application/activity entries. Build using Android Studio after `npm install && npm run build && npx cap add android && npx cap sync`.

The Android implementation sends an ONVIF WS-Discovery Probe to 239.255.255.250:3702 and collects ProbeMatches for a bounded timeout. It does not authenticate to devices and does not store passwords.

## iOS
The Swift source is a safe placeholder, not an active scanner. Full ONVIF multicast discovery requires Apple's multicast networking entitlement and the corresponding approval/configuration, plus a real-device test. The local-network usage description must be merged into Info.plist. Do not advertise iPhone ONVIF scan as available until entitlement, implementation, and hardware tests pass.

## Important
This source has not been compiled or tested against physical cameras yet. The Android scanner may return no results for cameras/DVRs with ONVIF discovery disabled, unsupported firmware, guest Wi-Fi client isolation, or different VLANs. Never expose camera ports or credentials to the public internet.
