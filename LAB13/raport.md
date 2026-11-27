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
- [ ] **B2** — reparăm pe rând cele trei greșeli (o greșeală → o reparație → rulăm iar)
- [ ] **B3** — verificare finală: `python -m pytest -q` → `3 passed`