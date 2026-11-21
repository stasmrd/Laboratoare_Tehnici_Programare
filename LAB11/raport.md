# Laboratorul 11: Procese și Evenimente Windows

Acest proiect ia niște date simple dintr-un fișier (JSON) și le transformă în **obiecte Python**. 
Scopul este să găsim programele și evenimentele care arată suspect (ca un virus).

## Ce fișiere avem?
- **`inventar.py`**: Aici este tot codul principal (clasele și logica).
- **`test_inventar.py`**: Aici sunt teste care verifică dacă codul funcționează bine.
- **folderul `start/`**: Aici sunt fișierele cu datele luate de pe calculator (`procese.json` și `evenimente.json`).

---

## Ce am făcut la fiecare exercițiu?

### Lucrarea A: Crearea obiectelor

**A1. Clasa `Proces`**
Am făcut un "șablon" pentru un proces. În loc să folosim liste sau dicționare greoaie, am creat un obiect care știe exact ce atribute are: `pid` (ID-ul), `nume`, `user` și `cale`.

**A2. Metoda `e_suspect` (la Proces)**
Am învățat procesul să gândească singur. Am scris o funcție care se uită la calea procesului. Dacă procesul rulează din foldere dubioase (cum ar fi `Temp` sau `Roaming`), atunci răspunde `True` (este suspect).

**A3. Clasa `Eveniment`**
Am făcut un șablon și pentru evenimente. Aici, metoda `e_suspect` verifică dacă evenimentul are un ID periculos (ex: 4625 înseamnă că cineva a greșit parola) sau dacă nivelul lui este "critical".

**A4. Citirea din JSON**
Am scris o funcție care deschide fișierul JSON și transformă fiecare rând de acolo într-un obiect `Proces`. Așa trecem de la date brute la obiecte adevărate.

### Lucrarea B: Gestionarea listelor și Raportul

**B1. Clasa `Inventar`**
Am făcut o "cutie" care ține toate procesele la un loc. Am învățat-o să se umple singură dintr-un fișier JSON și să ne spună câte procese are înăuntru.

**B2. Căutarea în Inventar**
Am adăugat două funcții:
- `suspecte()`: Ne dă doar procesele care sunt suspecte.
- `pe_user()`: Grupează procesele pe utilizatori (ex: câte are "ana", câte are "SYSTEM").

**B3. Raportul din terminal**
Am făcut funcția `main()`. Ea citește ce scriem noi în terminal. Dacă îi dăm comanda cu `--json`, salvează un raport cu toate alarmele într-un fișier. Dacă nu, doar afișează frumos pe ecran ce a găsit.

**B4. Testele**
Am scris niște teste simple care verifică dacă `e_suspect` funcționează corect. Un proces din `Temp` trebuie să iasă suspect, iar unul din `Windows` trebuie să iasă curat.

---

## Cum rulăm proiectul? (Comenzi în terminal)

Deschide terminalul în folderul principal (`LAB11`) și scrie:

**1. Ca să vezi raportul pe ecran:**
```bash
python -m arsenal.windows.inventar arsenal/windows/start
```
**2. Ca să vezi raportul ȘI să salvezi fișierul raport.json:**
```bash
python -m arsenal.windows.inventar arsenal/windows/start --json
```
**3. Ca să rulezi testele:**
```bash
python -m pytest -q arsenal/windows/test_inventar.py
```