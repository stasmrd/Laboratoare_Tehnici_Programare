# Raport Laborator 6 - Forensics

## 1. Ce ascundea mesajul cu straturi (din mesaj.txt)?
Mesajul era ascuns sub trei straturi de codare: base64, apoi hex, apoi din nou base64. După ce am aplicat decodarea succesivă, am descoperit că mesajul ascuns era:
`FLAG{straturi_de_encoding}`

## 2. Criptarea XOR (xor.bin)
Am spart fișierul încercând toate cele 256 de chei posibile. Cheia corectă este **128** (0x80).
Mesajul ascuns este: **Un singur octet tine tot secretul... gaseste-l! FLAG{xor_un_octet}**

## 3. Spargerea parolei prin dicționar (hashuri.txt)
Am comparat hash-ul MD5 cu fiecare cuvânt din wordlist. Parola găsită a fost: **password** 

## 4. fisa.json
Am folosit comanda:
`python arsenal/forensics/decode.py "737461736d7264"`
