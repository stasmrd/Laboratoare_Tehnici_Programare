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
print(p.pid, p.nume)
print(p)

#A2
print(p.e_suspect())  # True (update.exe din Temp)
