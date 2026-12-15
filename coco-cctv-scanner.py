#!/usr/bin/env python3
"""Coco CCTV local ONVIF WS-Discovery helper. Binds only to localhost."""
import json
import re
import socket
import time
import xml.etree.ElementTree as ET
from http.server import BaseHTTPRequestHandler, HTTPServer

GROUP = ("239.255.255.250", 3702)
PROBE = b'''<?xml version="1.0" encoding="UTF-8"?>
<e:Envelope xmlns:e="http://www.w3.org/2003/05/soap-envelope"
 xmlns:w="http://schemas.xmlsoap.org/ws/2004/08/addressing"
 xmlns:d="http://schemas.xmlsoap.org/ws/2005/04/discovery"
 xmlns:dn="http://www.onvif.org/ver10/network/wsdl">
 <e:Header><w:MessageID>uuid:coco-cctv-discovery</w:MessageID>
 <w:To>urn:schemas-xmlsoap-org:ws:2005:04:discovery</w:To>
 <w:Action>http://schemas.xmlsoap.org/ws/2005/04/discovery/Probe</w:Action></e:Header>
 <e:Body><d:Probe><d:Types>dn:NetworkVideoTransmitter</d:Types></d:Probe></e:Body>
</e:Envelope>'''

def discover():
    found = {}
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
    sock.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_TTL, 2)
    sock.settimeout(0.35)
    try:
        sock.sendto(PROBE, GROUP)
        deadline = time.monotonic() + 4.0
        while time.monotonic() < deadline:
            try:
                payload, address = sock.recvfrom(65535)
            except socket.timeout:
                continue
            ip = address[0]
            try:
                root = ET.fromstring(payload)
                xaddrs = next((el.text for el in root.iter() if el.tag.endswith("XAddrs") and el.text), "")
                scopes = next((el.text for el in root.iter() if el.tag.endswith("Scopes") and el.text), "")
                match = re.search(r"(?:onvif://www.onvif.org/name/)([^ ]+)", scopes)
                name = match.group(1).replace("_", " ") if match else "Kamera ONVIF"
                found[ip] = {"ip": ip, "name": name, "xaddr": (xaddrs or "").split(" ")[0]}
            except ET.ParseError:
                found[ip] = {"ip": ip, "name": "Perangkat ONVIF", "xaddr": ""}
    finally:
        sock.close()
    return sorted(found.values(), key=lambda item: item["ip"])

class Handler(BaseHTTPRequestHandler):
    def _cors(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Access-Control-Allow-Private-Network", "true")
    def do_OPTIONS(self):
        self.send_response(204); self._cors(); self.end_headers()
    def do_GET(self):
        if self.path not in ("/api/health", "/api/discover"):
            self.send_error(404); return
        try:
            data = {"ok": True, "devices": discover()} if self.path.endswith("discover") else {"ok": True}
            body = json.dumps(data).encode()
            self.send_response(200); self._cors()
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers(); self.wfile.write(body)
        except Exception as exc:
            body = json.dumps({"ok": False, "error": str(exc)}).encode()
            self.send_response(500); self._cors()
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers(); self.wfile.write(body)
    def log_message(self, *_args):
        pass

if __name__ == "__main__":
    print("Coco CCTV Scanner berjalan di http://127.0.0.1:8765")
    print("Tekan Ctrl+C untuk berhenti. Hanya menerima koneksi dari PC ini.")
    HTTPServer(("127.0.0.1", 8765), Handler).serve_forever()
