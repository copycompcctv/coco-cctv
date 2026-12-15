import Foundation
import Capacitor

@objc(CocoDiscoveryPlugin)
public class CocoDiscoveryPlugin: CAPPlugin, CAPBridgedPlugin {
    public let identifier = "CocoDiscoveryPlugin"
    public let jsName = "CocoDiscovery"
    public let pluginMethods: [CAPPluginMethod] = [
        CAPPluginMethod(name: "discoverOnvif", returnType: CAPPluginReturnPromise)
    ]

    @objc func discoverOnvif(_ call: CAPPluginCall) {
        // Intentionally fail closed until the app has Apple's required multicast
        // networking entitlement and a reviewed Network.framework implementation.
        // A normal iOS app cannot assume unrestricted UDP multicast discovery.
        call.resolve([
            "status": "unsupported",
            "devices": [],
            "message": "Pemindaian ONVIF multicast iPhone memerlukan izin jaringan multicast Apple yang sesuai. Fitur ini belum diaktifkan pada build iOS."
        ])
    }
}
