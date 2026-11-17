#A1
import re, base64
import hashlib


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
    if citibil(clar):
        print("cheie:", k, clar.decode())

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
