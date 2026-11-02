# | Laborator_9 | SI-261 | Mardari Stanislav |

import argparse, json, os, re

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


cai = citeste_linii("suid.txt")
print("---A1---")
print("linii SUID:", len(cai))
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
nume_unice = {c.split("/")[-1] for c in cai}  # set comprehension
print("---A2---")
print("SUID distincte:", len(nume_unice))
print()
#A3
GTFO = {"find", "vim.basic", "vim", "nmap", "cp", "bash",
        "less", "awk", "python3", "perl"}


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
suid = suid_constatari("start/suid.txt")
mari = [c for c in suid if c["risc"] == "mare"]
print(len(suid), "SUID,", len(mari), "cu risc mare")
print(sorted(c["nume"] for c in mari))
