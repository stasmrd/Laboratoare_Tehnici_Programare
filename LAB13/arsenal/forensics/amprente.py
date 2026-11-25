# LAB13 | Mardari Stanislav | SI-261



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
