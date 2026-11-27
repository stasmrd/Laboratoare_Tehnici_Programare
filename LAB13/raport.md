# Forensics — unealtă de amprentare fișiere

O unealtă mică ce ia un folder cu fișiere, se uită la primii octeți din
fiecare fișier ca să afle ce tip este (PNG, PDF, ZIP sau altceva) și îi
calculează o amprentă SHA-256. Folosește `with` peste tot, ca fișierele
să se închidă singure.

---

## Stadiu

### Lucrarea A — unealta de forensics

- [x] **A1** — `tip(head)`: aflăm tipul fișierului după magic bytes
- [x] **A2** — `amprenta_fisier(cale)`: citim cu `with` și calculăm SHA-256
- [x] **A3** — `scaneaza(folder)` + `main()` cu `argparse`
- [x] **A4** — trei teste cu `pytest` în `test_amprente.py`

### Lucrarea B — reparăm unealta stricată

- [x] **B1** — rulăm suita din `reparare/` și citim eșecurile (`3 failed`)
- [x] **B2** — reparăm pe rând cele trei greșeli (o greșeală → o reparație → rulăm iar)
- [x] **B3** — verificare finală: `python -m pytest -q` → `3 passed`

## Cum se rulează

Unealta (din rădăcina depozitului):

```bash
python -m arsenal.forensics.amprente arsenal/forensics/probe
```

Testele din Lucrarea A:
```bash
python -m pytest -q arsenal/forensics/test_amprente.py
```
### 2. O secțiune scurtă „Ce face unealta" (A1–A3, pe scurt)

## Ce face unealta

- **`tip(head)`** — se uită la primii octeți și spune tipul: PNG, PDF,
  ZIP sau `necunoscut`. `return "necunoscut"` e după buclă, ca să fie
  verificate toate semnăturile.
- **`amprenta_fisier(cale)`** — deschide fișierul cu `with open(cale, "rb")`,
  îl citește ca octeți și întoarce nume, tip și SHA-256 (primele 16
  caractere).
- **`scaneaza(folder)`** — ia toate fișierele din folder, sortate, sare
  peste subfoldere și le amprentează pe rând.
- **`main()`** — primește folderul din linia de comandă cu `argparse` și
  tipărește un rând pe fișier.

## Teste

**Lucrarea A** — `arsenal/forensics/test_amprente.py` are trei teste care
rulează unealta pe `probe/` și verifică rezultate exacte (tipul după
magic bytes, amprenta fixă a unui PNG, numărul de fișiere scanate).
Rezultat: `3 passed`.

**Lucrarea B** — `reparare/amprente.py` avea trei greșeli. Le-am reparat
pe rând, fără să modific testele:

1. `return "necunoscut"` era în buclă → mutat după buclă.
2. fișierul era deschis cu `'r'` (text) → schimbat în `'rb'` (binar).
3. amprenta era tăiată `[:8]` → schimbat în `[:16]`.

Rezultat: `3 passed`.