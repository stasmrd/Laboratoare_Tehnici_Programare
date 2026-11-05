from my_enum import citeste_linii

#B1

def cai(fisier):
    # TODO: intoarce MULTIMEA cailor din fisier (foloseste citeste_linii din enum)
    cai_lst = citeste_linii(fisier)
    cai_lst_unice = []
    for c in cai_lst:
        if c not in cai_lst_unice:
            cai_lst_unice.append(c)
    return cai_lst_unice

baza = cai("start/baza_suid.txt")
acum = cai("start/suid.txt")
print("baza:", len(baza), " acum:", len(acum))

#B2
noi = []
for line in acum:
    if line not in baza:
        noi.append(line)
print(len(noi), "SUID noi fata de sistemul curat")
for c in sorted(noi):
    print(" ", c)

