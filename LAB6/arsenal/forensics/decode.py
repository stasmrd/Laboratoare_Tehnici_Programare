#A1
import re, base64

s = "Salut"
b = s.encode()          # bytes
print(b, b[0])          # b"Salut" 83
# TODO: tipareste b.hex() si refa bytes din hex
#       cu bytes.fromhex(...)
bhex = b.hex()
bythex = bytes.fromhex(bhex)
print(bhex, bythex)
print()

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
