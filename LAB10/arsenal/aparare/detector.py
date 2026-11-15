import argparse, json
from collections import Counter
from arsenal.aparare.parse_auth import citeste_esecuri, pe_ip


print('\n---B1---')
def suspecti(counts, prag=10):
    if prag < 1:
        raise ValueError(f"prag invalid: {prag} (cel putin 1)")
    # TODO: intoarce lista de (ip, n) cu n >= prag,
    #       sortata descrescator dupa n
    ip_lst = []
    for c in counts:
        n = counts[c]
        if n >= prag:
            elem = (c,n)
            ip_lst.append(elem)
    sorted_ip_lst = sorted(ip_lst, reverse=True, key=lambda x: x[1])
    return sorted_ip_lst

from collections import Counter

c = Counter({"203.0.113.9": 13, "198.51.100.7": 2})
print(suspecti(c))
print(suspecti(c, prag=2))

print('\n---B2---')
# La rularea comenzii in terminal:
# python -c "from arsenal.aparare.detector import suspecti; suspecti({}, 0)"
# am primit: ValueError: prag invalid: 0 (cel putin 1)

print('\n---B3---')
def main():
    p = argparse.ArgumentParser()
    p.add_argument("log")
    p.add_argument("--prag", type=int, default=10)
    p.add_argument("--json", action="store_true")
    a = p.parse_args()
    esecuri = citeste_esecuri(a.log)
    counts = Counter(e["ip"] for e in esecuri)
    sus = suspecti(counts, a.prag)
    # TODO: cu --json, scoate json.dumps cu {esecuri, pe_ip, suspecti};
    #       fara, un rezumat cu "BRUTE FORCE" pe fiecare suspect

    print("Esecuri de audentificare:", len(esecuri))
    counts = pe_ip(esecuri)
    for ip, n in counts.most_common():
        print(f"  {ip}: {n}")
    print(f"Suspecti (prag {a.prag}):")
    print(f'{sus[0][0]}  ({sus[0][1]} incercari)  BRUTE FORCE')

if __name__ == "__main__":
    main()