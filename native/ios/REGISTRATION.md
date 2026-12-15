# iOS plugin registration note

The current iOS file is a placeholder and is not yet registered or enabled. After generating the iOS project on macOS with Xcode:

1. Add `native/ios/CocoDiscoveryPlugin.swift` to the Xcode app target.
2. Add the `NSLocalNetworkUsageDescription` key from `InfoPlist-additions.xml` to the app's Info.plist.
3. Register the plugin instance with the Capacitor bridge in the generated app's bridge setup (for example, the app's CAPBridgeViewController setup).
4. Do not enable a real multicast scan until the Apple multicast networking entitlement is approved and a Network.framework implementation is added and tested on a physical iPhone.

The placeholder intentionally reports `unsupported`; it must not be presented as a working iPhone scanner.
