package id.copycomputer.cococctv;

import android.net.wifi.WifiManager;
import android.content.Context;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.JSObject;
import com.getcapacitor.annotation.CapacitorPlugin;
import java.net.*;
import java.nio.charset.StandardCharsets;
import java.util.*;
import java.util.regex.*;

@CapacitorPlugin(name = "CocoDiscovery")
public class CocoDiscoveryPlugin extends Plugin {
  private static final String GROUP = "239.255.255.250";
  private static final int PORT = 3702;
  private static final String PROBE =
    "<?xml version=\"1.0\" encoding=\"UTF-8\"?>" +
    "<e:Envelope xmlns:e=\"http://www.w3.org/2003/05/soap-envelope\" " +
    "xmlns:w=\"http://schemas.xmlsoap.org/ws/2004/08/addressing\" " +
    "xmlns:d=\"http://schemas.xmlsoap.org/ws/2005/04/discovery\" " +
    "xmlns:dn=\"http://www.onvif.org/ver10/network/wsdl\">" +
    "<e:Header><w:MessageID>uuid:" + UUID.randomUUID() + "</w:MessageID>" +
    "<w:To>urn:schemas-xmlsoap-org:ws:2005:04:discovery</w:To>" +
    "<w:Action>http://schemas.xmlsoap.org/ws/2005/04/discovery/Probe</w:Action></e:Header>" +
    "<e:Body><d:Probe><d:Types>dn:NetworkVideoTransmitter</d:Types></d:Probe></e:Body></e:Envelope>";

  @PluginMethod
  public void discoverOnvif(PluginCall call) {
    int timeoutMs = Math.max(1500, Math.min(call.getInt("timeoutMs", 5000), 12000));
    getBridge().execute(() -> {
      WifiManager wifi = (WifiManager) getContext().getApplicationContext().getSystemService(Context.WIFI_SERVICE);
      WifiManager.MulticastLock lock = null;
      LinkedHashMap<String, JSObject> found = new LinkedHashMap<>();
      MulticastSocket socket = null;
      try {
        if (wifi != null) {
          lock = wifi.createMulticastLock("coco-cctv-onvif");
          lock.setReferenceCounted(false);
          lock.acquire();
        }
        socket = new MulticastSocket();
        socket.setSoTimeout(350);
        socket.setTimeToLive(2);
        byte[] payload = PROBE.getBytes(StandardCharsets.UTF_8);
        InetAddress group = InetAddress.getByName(GROUP);
        socket.send(new DatagramPacket(payload, payload.length, group, PORT));
        long end = System.currentTimeMillis() + timeoutMs;
        byte[] buffer = new byte[16384];
        while (System.currentTimeMillis() < end) {
          try {
            DatagramPacket packet = new DatagramPacket(buffer, buffer.length);
            socket.receive(packet);
            String xml = new String(packet.getData(), packet.getOffset(), packet.getLength(), StandardCharsets.UTF_8);
            Matcher matcher = Pattern.compile("<(?:[^:>]+:)?XAddrs[^>]*>(.*?)</(?:[^:>]+:)?XAddrs>", Pattern.DOTALL | Pattern.CASE_INSENSITIVE).matcher(xml);
            String xaddr = matcher.find() ? matcher.group(1).trim().split("\\s+")[0] : "";
            String ip = packet.getAddress().getHostAddress();
            if (!xaddr.isEmpty()) {
              try { URI uri = URI.create(xaddr); if (uri.getHost() != null) ip = uri.getHost(); } catch (Exception ignored) {}
            }
            String name = "Perangkat ONVIF";
            Matcher scope = Pattern.compile("onvif://www.onvif.org/name/([^\\s<]+)", Pattern.CASE_INSENSITIVE).matcher(xml);
            if (scope.find()) name = URLDecoder.decode(scope.group(1), "UTF-8");
            JSObject item = new JSObject();
            item.put("name", name);
            item.put("ip", ip);
            item.put("xaddr", xaddr);
            found.put(ip + "|" + xaddr, item);
          } catch (SocketTimeoutException ignored) {}
        }
        JSObject result = new JSObject();
        JSArrayCompat devices = new JSArrayCompat();
        for (JSObject item : found.values()) devices.put(item);
        result.put("devices", devices.array);
        result.put("status", "ok");
        call.resolve(result);
      } catch (SecurityException e) {
        JSObject result = new JSObject(); result.put("status", "permission_denied"); result.put("message", e.getMessage()); call.resolve(result);
      } catch (Exception e) {
        JSObject result = new JSObject(); result.put("status", "error"); result.put("message", e.getMessage()); call.resolve(result);
      } finally {
        if (socket != null) socket.close();
        if (lock != null && lock.isHeld()) lock.release();
      }
    });
  }

  private static class JSArrayCompat {
    final com.getcapacitor.JSArray array = new com.getcapacitor.JSArray();
    void put(JSObject value) { array.put(value); }
  }
}
