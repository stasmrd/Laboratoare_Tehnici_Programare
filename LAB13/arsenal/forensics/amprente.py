# LAB13 | Mardari Stanislav | SI-261

import os, hashlib


MAGIC = {b"\x89PNG": "PNG", b"%PDF": "PDF", b"PK\x03\x04": "ZIP"}


def tip(head):
    # TODO: pentru fiecare (semnatura, nume) din MAGIC,
    #   daca head.startswith(semnatura) intoarce nume;
    #   dupa bucla, intoarce "necunoscut"
    for semnatura, nume in MAGIC.items():
        if head.startswith(semnatura):
            return nume
    return "necunoscut"

#A1
print('------')
print(tip(b"\x89PNG\r\n"), tip(b"%PDF-1.4"), tip(b"text"))


def amprenta_fisier(cale):
    with open(cale, "rb") as f:  # "rb" = binar; with = inchide singur
        date = f.read()
    # TODO: intoarce {"nume": os.path.basename(cale),
    #   "tip": tip(date[:8]),
    #   "sha256": hashlib.sha256(date).hexdigest()[:16]}
    return {
            f"'nume': '{os.path.basename(cale)}', "
            f"'tip': '{tip(date[:8])}', "
            f"'sha256': '{hashlib.sha256(date).hexdigest()[:16]}'"
            }

#A2
print('------')
print(amprenta_fisier("probe/imagine.png"))
