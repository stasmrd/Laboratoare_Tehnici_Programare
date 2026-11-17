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

## B1. Magic bytes
Am scris o funcție care citește primii 8 octeți ai unui fișier (modul "rb") și compară începutul acestuia cu semnăturile standard. 
Fișierul `foto.jpg` a fost identificat corect ca fiind de tip **jpeg**, deoarece începe cu octeții `b"\xff\xd8"`.

## B2. Strings
Folosind expresia regulată `rb"[ -~]{4,}"`, am extras secvențele de text imprimabil din fișierul `ascuns.png`. 
Printre datele tehnice ale imaginii (IHDR, IDAT, IEND), am descoperit la finalul acesteia o arhivă ZIP lipită (marcată prin secvența `PK`) care conținea fișierul `secret.txt`.
Mesajul ascuns descoperit este: **FLAG{ascuns_prin_carving}**.

## B3. Metadate EXIF și GPS
Am extras metadatele din `foto.jpg` folosind biblioteca Pillow. Fișierul conține metadate EXIF, dezvăluind că poza a fost făcută cu un dispozitiv **Apple iPhone 13** pe data de **14.09.2026**. 
Am identificat blocul GPS (tag-ul 34853) și am extras coordonatele: emisfera N pentru latitudine și E pentru longitudine. După convertirea din (Grade, Minute, Secunde) în grade zecimale, coordonatele indică poziția:

Latitudine: **47.0166**\
Longitudine: **28.8575**

## B4. File carving: extragerea arhivei ascunse
Am folosit tehnica de file carving căutând semnătura arhivei ZIP (`PK\x03\x04`) direct în octeții imaginii `ascuns.png`. Semnătura a fost găsită la octetul **782**. Am extras tot conținutul de la acea poziție până la finalul fișierului și l-am salvat ca `gasit.zip`. La dezarhivare, am obținut fișierul `secret.txt` care conținea mesajul **FLAG{ascuns_prin_carving}**.

## B5. Ascunderea unui mesaj prin LSB
Am ascuns mesajul "FLAG{ascuns_in_pixeli}" în poza foto.jpg. Am transformat textul în biți (0 și 1) și i-am pus în ultimul bit al fiecărei culori (R, G, B) din fiecare pixel. Am salvat rezultatul ca stego.png ca să nu se piardă datele la compresie.

## B6. Dezvăluirea mesajului
Am aplicat procesul invers de la B5. Am citit poza `stego.png` și am extras ultimul bit al fiecărei culori (R, G, B) din fiecare pixel. Am grupat biții câte 8, i-am transformat în caractere și m-am oprit când am dat de octetul 0 (null). Mesajul recuperat cu succes a fost **FLAG{ascuns_in_pixeli}**.