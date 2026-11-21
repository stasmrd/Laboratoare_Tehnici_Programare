# A1

from dataclasses import dataclass, asdict
import json

CAI_SUSPECTE = ("\\Temp\\", "\\Roaming\\")

@dataclass
class Proces:
    pid: int
    nume: str
    user: str
    cale: str

    def e_suspect(self):
    # TODO: True daca una din CAI_SUSPECTE e in self.cale
        for cale in CAI_SUSPECTE:
            if cale in self.cale:
                return True


p = Proces(3120, "update.exe", "ana", r"C:\Users\ana\AppData\Local\Temp\update.exe")
print('------')
print(p.pid, p.nume)
print(p)

#A2
print('------')
print(p.e_suspect())  # True (update.exe din Temp)

#A3
SUSPECTE_ID = {4625, 1102, 7045}

@dataclass
class Eveniment:
    id: int; nivel: str; sursa: str; cont: str; mesaj: str
    def e_suspect(self):
        # TODO: True daca self.id in SUSPECTE_ID SAU self.nivel == "critical"
        if self.id in SUSPECTE_ID:
            return True
        else:
            self.nivel = "critical"
            return False

e = Eveniment(4625, "normal", "google.com", "stas", "mrd")
print('------')
print(e.e_suspect())
print(e.nivel)

#A4
def procese_din_json(cale):
    with open(cale, encoding="utf-8") as f:
        # TODO: intoarce [Proces(**d) for d in json.load(f)]
            return [Proces(**d) for d in json.load(f)]


procese = procese_din_json("start/procese.json") # arsenal/windows/
print('------')
print("procese:", len(procese))
print("suspecte:", sum(1 for p in procese if p.e_suspect()))

#B1
@dataclass
class Inventar:
    procese: list

    @classmethod
    def din_json(cls, cale):
        with open(cale, encoding="utf-8") as f:
            # TODO: return cls([Proces(**d) for d in json.load(f)])
            return cls([Proces(**d) for d in json.load(f)])

    def __len__(self):
        return len(self.procese)

    def suspecte(self):
        # TODO: lista proceselor cu p.e_suspect()
        return [p for p in self.procese if p.e_suspect()]

    def pe_user(self):
        # TODO: dict user -> lista de nume (foloseste setdefault)
        rezultat = {}
        for p in self.procese:
            rezultat.setdefault(p.user, []).append(p.nume)
        return rezultat

inv = Inventar.din_json("start/procese.json") # arsenal/windows/
print('------')
print("procese:", len(inv))

#B2
print('------')
for p in inv.suspecte():
    print(f"  [{p.pid}] {p.nume}  {p.cale}")
print(inv.pe_user())
