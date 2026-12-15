#!/usr/bin/env python3
"""Coco CCTV local ONVIF WS-Discovery bridge. Loopback only; no credentials stored."""
import json, re, socket, time, uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse
from xml.etree import ElementTree as ET

HOST, PORT = "127.0.0.1", 8765
MULTICAST = ("239.255.255.250", 3702)
PROBE = """<?xml version="1.0" encoding="UTF-8"?>
<e:Envelope xmlns:e="http://www.w3.org/2003/05/soap-envelope"
 xmlns:w="http://schemas.xmlsoap.org/ws/2004/08/addressing"
 xmlns:d="http://schemas.xmlsoap.org/ws/2005/04/discovery"
 xmlns:dn="http://www.onvif.org/ver10/network/wsdl">
 <e:Header><w:MessageID>urn:uuid:%s</w:MessageID>
 <w:To>urn:schemas-xmlsoap-org:ws:2005:04:discovery</w:To>
 <w:Action>http://schemas.xmlsoap.org/ws/2005/04/discovery/Probe</w:Action></e:Header>
 <e:Body><d:Probe><d:Types>dn:NetworkVideoTransmitter</d:Types></d:Probe></e:Body>
</e:Envelope>"""

def ip_from_xaddr(value):
    match = re.match(r"https?://([^/:]+)", value or "", re.I)
    return match.group(1) if match else ""

def discover(timeout=5.0):
    found = {}
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_TTL, 2)
    sock.settimeout(0.35)
    try:
        try:
            addresses = sorted({item[4][0] for item in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET)})
        except OSError:
            addresses = []
        sent = False
        for address in addresses:
            try:
                sock.bind((address, 0))
                sock.sendto((PROBE % uuid.uuid4()).encode(), MULTICAST)
                sent = True
                break
            except OSError:
                continue
        if not sent:
            sock.sendto((PROBE % uuid.uuid4()).encode(), MULTICAST)
        deadline = time.time() + timeout
        while time.time() < deadline:
            try:
                packet, source = sock.recvfrom(65535)
            except socket.timeout:
                continue
            try:
                root = ET.fromstring(packet)
                values = {}
                for element in root.iter():
                    tag = element.tag.split("}")[-1]
                    if tag in ("XAddrs", "Scopes"):
                        values[tag] = (element.text or "").strip()
                xaddrs = values.get("XAddrs", "").split()
                xaddr = next((x for x in xaddrs if x.startswith(("http://", "https://"))), "")
                ip = ip_from_xaddr(xaddr) or source[0]
                name = ""
                for scope in values.get("Scopes", "").split():
                    if "name/" in scope.lower():
                        name = scope.rsplit("/", 1)[-1].replace("_", " ")
                        break
                found[(ip, xaddr)] = {"ip": ip, "name": name or "Perangkat ONVIF",
                                      "xaddr": xaddr, "source": source[0], "protocol": "ONVIF"}
            except ET.ParseError:
                continue
    finally:
        sock.close()
    return sorted(found.values(), key=lambda item: (item["ip"], item["name"]))

class Handler(BaseHTTPRequestHandler):
    def log_message(self, *_):
        pass
    def send_cors_headers(self):
        origin = self.headers.get("Origin", "")
        allowed = origin if origin == "https://copycompcctv.github.io" or origin.startswith("https://copycompcctv.github.io/") else "null"
        self.send_header("Access-Control-Allow-Origin", allowed)
        self.send_header("Vary", "Origin")
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Access-Control-Allow-Private-Network", "true")
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
    def do_OPTIONS(self):
        self.send_response(204); self.send_cors_headers(); self.end_headers()
    def do_GET(self):
        if urlparse(self.path).path != "/api/discover":
            self.send_response(404); self.end_headers(); return
        try:
            body = json.dumps({"ok": True, "devices": discover()}, ensure_ascii=False).encode()
            self.send_response(200); self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body))); self.send_cors_headers(); self.end_headers()
            self.wfile.write(body)
        except Exception as exc:
            body = json.dumps({"ok": False, "error": str(exc), "devices": []}).encode()
            self.send_response(500); self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body))); self.send_cors_headers(); self.end_headers()
            self.wfile.write(body)

if __name__ == "__main__":
    print("Coco CCTV ONVIF Scanner")
    print("Layanan hanya tersedia di PC ini: http://127.0.0.1:%d" % PORT)
    print("Pastikan PC dan kamera/DVR berada pada LAN yang sama.")
    try:
        ThreadingHTTPServer((HOST, PORT), Handler).serve_forever()
    except OSError as exc:
        print("Tidak dapat membuka layanan:", exc)
        input("Tekan Enter untuk keluar...")
