import base64

K1 = ""  # DNS Exfiltration (PCAP)
K2 = ""  # LSB Steganography (Wayback PNG)
K3 = ""  # SunCalc HHMM (Chronolocation)
K4 = ""  # OSM Note [ECLIPSE]
FLICKR_CIPHER = ""  # EXIF UserComment

if K1 and K2 and K3 and not FLICKR_CIPHER:
    key = (K1 + K2 + K3).encode()
    data = open("drop.enc", "rb").read()
    open("recovered_scene.jpg", "wb").write(bytes(data[i] ^ key[i % len(key)] for i in range(len(data))))
    print("[OK] Recovered recovered_scene.jpg!")
elif K1 and K2 and K3 and K4 and FLICKR_CIPHER:
    key = (K1 + K2 + K3 + K4).encode()
    raw = base64.b64decode(FLICKR_CIPHER)
    print("BLACKBOX URL:", "".join(chr(raw[i] ^ key[i % len(key)]) for i in range(len(raw))))
else:
    print("[!] Thieu khoa giai ma.")
