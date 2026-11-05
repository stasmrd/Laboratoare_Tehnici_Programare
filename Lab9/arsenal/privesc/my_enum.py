# | Laborator_9 | SI-261 | Mardari Stanislav |

import argparse, json, os
from tkinter.filedialog import Open


#A1
def citeste_linii(cale):
    with open(cale, encoding="utf-8") as f:
        # TODO: intoarce lista liniilor .strip(), fara cele goale si fara cele cu #
        linii = f.readlines()

    rezultat = []
    for linie in linii:
        linie = linie.strip()
        if not linie:
            continue
        if linie.startswith("#"):
            continue
        rezultat.append(linie)
    return rezultat


cai = citeste_linii("start/suid.txt")
print("---A1---")
# print("linii SUID:", len(cai))
print()
#A2
def nume(cale):
    # TODO: intoarce ce e dupa ultimul "/"  (vezi rsplit)
    with open(cale, encoding="utf-8") as f:
        linii = f.readlines()

    rezultat = []
    for linie in linii:
        linie = linie.strip()
        if not linie:
            continue
        if linie.startswith("/"):
            continue

    return rezultat.append([-1])

cai = citeste_linii("suid.txt")
# nume_unice = {c.split("/")[-1] for c in cai}  # set comprehension
print("---A2---")
# print("SUID distincte:", len(nume_unice))
print()
#A3
GTFO = {"find", "vim.basic", "vim", "nmap", "cp", "bash",
        "less", "awk", "python3", "perl"}

#A3
def suid_constatari(cale):
    cai = citeste_linii(cale)
    cai = {c.split("/")[-1] for c in cai}
    suid_dict_list = []
    for c in cai:
        suid_dict = {}
        suid_dict["cale"] = c
        suid_dict["nume"] = c.split("/")[-1]
        if suid_dict["nume"] in GTFO:
            suid_dict["risc"] = "mare"
        else:
            suid_dict["risc"] = "normal"
        suid_dict_list.append(suid_dict)
    return suid_dict_list

print("---A3---")
# suid = suid_constatari("start/suid.txt")
# mari = [c for c in suid if c["risc"] == "mare"]
# print(len(suid), "SUID,", len(mari), "cu risc mare")
# print(sorted(c["nume"] for c in mari))
print()

#A4
print("---A4---")
def sudo_constatari(cale):
    out = []
    for ln in citeste_linii(cale):
        user, drept = ln.split(" : ", 1)  # despachetare in tuplu
        # TODO: adauga {"user": user.strip(), "drept": drept.strip(),
        #   "risc": "mare" daca "NOPASSWD" in drept, altfel "normal"}
        sudo_dict = {}
        sudo_dict["user"] = user.strip()
        sudo_dict["drept"] = drept.strip()
        if "NOPASSWD" in sudo_dict["drept"]:
            sudo_dict["risc"] = "mare"
        else:
            sudo_dict["risc"] = "normal"
        out.append(sudo_dict)
    return out


def cron_constatari(cale):
    # TODO: campuri = ln.split(); user = campuri[5];
    #   comanda = " ".join(campuri[6:]); dict cu user si comanda
    out = []
    for ln in citeste_linii(cale):
        campuri = ln.split()
        user = campuri[5]
        comanda = "".join(campuri[6:])
        cron_dict = {}
        cron_dict["user"] = user
        cron_dict["comanda"] = comanda
        out.append(cron_dict)
    return out


def enumereaza(d):
    return {
        "suid": suid_constatari(os.path.join(d, "suid.txt")),
        "sudo": sudo_constatari(os.path.join(d, "sudo.txt")),
        "cron": cron_constatari(os.path.join(d, "crontab.txt")),
    }
# print(enumereaza("start"))

print("---A5---")
#
# def main():
#     p = argparse.ArgumentParser()
#     p.add_argument("capturi")
#     p.add_argument("--json", action="store_true")
#     a = p.parse_args()
#     raport = enumereaza(a.capturi)
#     if a.json:
#         print(json.dumps(raport, indent=2, ensure_ascii=False))
#         return
#     user_list = set()
#     for categorie, lista in raport.items():
#         mari = [c for c in lista if c.get("risc") == "mare"]
#         print(f"{categorie}: {len(lista)} gasite, {len(mari)} cu risc mare")
#         if categorie == "sudo" or categorie == "cron":
#             for l in lista:
#                 user_list.add(l["user"])
#     # TODO: utilizatorii implicati = multimea userilor din sudo REUNITA cu cei din cron
#     print(f"Utilizatori implicati: {user_list}")
#     with open("enum.json", "w", encoding="utf-8") as f:
#         json.dump(raport, f, indent=2, ensure_ascii=False)
#     print("Raport salvat in enum.json")
#
#
# if __name__ == "__main__":
#     main()

#B1
# def cai(fisier):
#     # TODO: intoarce MULTIMEA cailor din fisier (foloseste citeste_linii din enum)
#     cai_dict = []
#     with open(fisier, 'r') as f:
#         cai_dict.append(citeste_linii(f))
#         baza = cai("start/baza_suid.txt")
#         acum = cai("start/suid.txt")
#         print("baza:", len(baza), " acum:", len(acum))
#         return cai_dict
#         # print("baza:", len(baza), " acum:", len(acum))
#
#
# print(cai("suid.txt"))