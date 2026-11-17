#A1
# TODO: IMPORTS
import re, base64
import hashlib
import argparse, json
from PIL import Image
from PIL.ExifTags import TAGS
import zipfile

s = "Salut"
b = s.encode()          # bytes
print(b, b[0])          # b"Salut" 83
# TODO: tipareste b.hex() si refa bytes din hex
#       cu bytes.fromhex(...)
bhex = b.hex()
bythex = bytes.fromhex(bhex)
print(bhex, bythex)
print("----------------------")

#A2
def ghici_strat(s):
    # TODO: daca are %xx -> "url"
    # TODO: daca doar 0-9 a-f si lungime para -> "hex"
    # TODO: daca doar A-Za-z0-9+/= -> "base64"
    url_search = re.search(r'^%\S\S', s)
    hex_search = re.search(r'^[a-f,0-9]+$',s)
    base_search = re.search(r'^[A-Za-z0-9+/]+={0,2}$',s)
    if url_search:
        return "url"
    if hex_search and len(s)%2 == 0:
        return "hex"
    if base_search:
        return "base64"
    return "necunoscut"

print(ghici_strat("%2Fetc"))   # url
print(ghici_strat("48656c6c6f"))  # hex
print("----------------------")

#A3
from urllib.parse import unquote
# TODO: pentru fiecare strat, decodeaza
#   base64 -> base64.b64decode(s)
#   hex    -> bytes.fromhex(s)
#   url    -> unquote(s).encode()
# intoarce (strat, rezultat_bytes)

def desfa(s):
    strat = ghici_strat(s)
    rezultat_bytes = None
    if strat == "base64":
        rezultat_bytes = base64.b64decode(s)
    elif strat == "hex":
        rezultat_bytes = bytes.fromhex(s)
    elif strat == "url":
        rezultat_bytes = unquote(s).encode()

    return strat, rezultat_bytes

#A4
def citibil(b):
    # TODO: True daca toti octetii sunt 32..126
    return all(32 <= c < 127 for c in b)


val = "NTM1OTU3NTk="
for _ in range(8):
    strat, b = desfa(val)
    # TODO: daca citibil(b): opreste si tipareste
    #       altfel val = b.decode(); continua
    if b is None:
        break  # nu mai stim sa decodam, ne oprim
    if not citibil(b):
        break  # a iesit gunoi, ramanem cu val-ul de dinainte
    val = b.decode()  # stratul e bun, il pastram
    print(f"{strat} = {val}")
print("----------------------")

#A5
date = open("probe/xor.bin", "rb").read()
for k in range(256):
    clar = bytes(byte ^ k for byte in date)
    # TODO: daca citibil(clar):
    #       print("cheie:", k, clar.decode())
    if citibil(clar) and "FLAG" in clar.decode():
        print("cheie:", k, clar.decode())
print("----------------------")

#A6
tinta = open("probe/hashuri.txt").readline().strip()
print(len(tinta))   # 32 md5 / 40 sha1 / 64 sha256
for cuv in open("probe/wordlist.txt", encoding="latin1"):
    cuv = cuv.strip()
    # TODO: daca hashlib.md5(cuv.encode()).hexdigest()
    #       == tinta: print("gasit:", cuv); break
    if hashlib.md5(cuv.encode()).hexdigest() == tinta:
        print("gasit: ", cuv)
        break
print("----------------------")

#A7

p = argparse.ArgumentParser()
p.add_argument("intrare")          # sir sau cale
p.add_argument("--fisier", action="store_true")
a = p.parse_args()
# TODO: daca a.fisier, citeste octetii din cale;
#       altfel trateaza intrarea ca sir
# TODO: salveaza {strat, rezultat} in
#       arsenal/forensics/fisa.json
if a.fisier:
    with open(a.intrare, "r") as f:
        s = f.read().strip()
else:
    s = a.intrare

tip, rez = desfa(s)

if rez:
    txt = rez.decode('utf-8', errors='ignore')
else:
    txt = ""

with open("arsenal/forensics/fisa.json", "w") as f:
    json.dump({"strat": tip, "rezultat": txt}, f, indent=4)

print("Fisier salvat")
print("----------------------")

#B1
def tip_real(cale):
    cap = open(cale, "rb").read(8)
    # TODO: daca cap incepe cu b"%PDF" -> "pdf"
    #       b"\x89PNG" -> "png" ; b"\xff\xd8" -> "jpeg"
    #       b"PK\x03\x04" -> "zip/docx"
    if cap.startswith(b"%PDF"):
        return "pdf"
    if cap.startswith(b"\x89PNG"):
        return "png"
    if cap.startswith(b"\xff\xd8"):
        return "jpeg"
    if cap.startswith(b"PK\x03\x04"):
        return "zip/docx"
    return cap.hex()
print(tip_real("probe/foto.jpg"))
print("----------------------")

#B2
date = open("probe/ascuns.png", "rb").read()
# TODO: for m in re.findall(rb"[ -~]{4,}", date):
#           print(m.decode())
for m in re.findall(rb"[ -~]{4,}", date):
    print(m.decode())
# cauta un indiciu: o cale, un mesaj, un nume de fisier
print("----------------------")

#B3

exif = Image.open("probe/foto.jpg")._getexif() or {}
for id, val in exif.items():
    print(TAGS.get(id, id), "=", val)
# TODO: ia blocul GPS (tag 34853) si tipareste
#       latitudinea si longitudinea
    if id == 34853:
        print("GPS GASIT:", val)
print("----------------------")

#B4
date = open("probe/ascuns.png", "rb").read()
i = date.find(b"PK\x03\x04")
# TODO: daca i != -1:
#   open("gasit.zip","wb").write(date[i:])
#   print("arhiva extrasa de la octetul", i)
# apoi dezarhiveaza si vezi ce era inauntru

if i != -1:
    open("gasit.zip", "wb").write(date[i:])
    print("arhiva extrasa de la octetul", i)


with zipfile.ZipFile("gasit.zip", "r") as z:
    z.extractall("probe")
    print("Fisiere extrase:", z.namelist())
print("----------------------")

#B5
img = Image.open("probe/foto.jpg").convert("RGB")
px = list(img.getdata())
mesaj = b"FLAG{ascuns_in_pixeli}"
biti = "".join(f"{x:08b}" for x in mesaj)
# TODO: pentru fiecare bit, ia un canal si pune
#   canal = (canal & ~1) | int(bit)
# TODO: img.putdata(px_nou); img.save("stego.png")
px_nou = []
nr = 0

for pixel in px:
    r, g, b = pixel

    if nr < len(biti):
        r = (r & ~1) | int(biti[nr])
        nr = nr + 1
    if nr < len(biti):
        g = (g & ~1) | int(biti[nr])
        nr = nr + 1
    if nr < len(biti):
        b = (b & ~1) | int(biti[nr])
        nr = nr + 1

    px_nou.append((r, g, b))

img.putdata(px_nou)
img.save("stego.png")
print("poza salvata")
print("----------------------")

#B6
# L-am adaugat sub forma de comentariu pentru ca outputul este foarte mare.
# px = list(Image.open("stego.png").convert("RGB").getdata())
# biti = ""
#
# for (r, g, b) in px:
#     biti += str(r & 1)
#     biti += str(g & 1)
#     biti += str(b & 1)
#
# text = ""
# for i in range(0, len(biti), 8):
#     octet = biti[i:i+8]
#     if octet == "00000000":
#         break
#     text += chr(int(octet, 2))
#
# print(text)
