EPS = "ε"
END = "$"

# returneaza multimea FIRST pentru o secventa de simboluri
# AB -> FIRST(A) fara EPS + FIRST(B) daca A poate produce EPS
def first_secventa(secventa, first, terminale):
    if not secventa or secventa == [EPS]:
        return {EPS}
    rezultat = set()  # Multimea FIRST pentru secventa curenta
    for simbol in secventa: 
        if simbol == EPS:
            curent = {EPS}
        elif simbol in terminale: 
            curent = {simbol}
        else:
            curent = first[simbol]
        rezultat.update(curent - {EPS}) # Adauga toate simbolurile FIRST curente, fara EPS
        if EPS not in curent: # Daca simbolul curent nu poate produce EPS, iesim din bucla
            break
        else: # Daca simbolul curent poate produce EPS, continuam cu urmatorul simbol
            rezultat.add(EPS)
    return rezultat


def compute_first(g):
    first = {n: set() for n in g.neterminale}
    schimbat = True
    while schimbat:
        schimbat = False
        for stanga, alternative in g.productii.items(): # Pentru fiecare neterminal si alternativele sale
            for rhs in alternative:
                vechi = len(first[stanga])
                first[stanga].update(first_secventa(rhs, first, g.terminale))
                schimbat |= len(first[stanga]) != vechi # Daca s-a adaugat ceva nou in FIRST, continuam iteratia
    return first


def compute_follow(g, first):
    follow = {n: set() for n in g.neterminale}
    follow[g.start].add(END)
    schimbat = True
    while schimbat: # pana nu se mai poate schimba nimic
        schimbat = False
        for stanga, alternative in g.productii.items(): #alternative = {rhs1, rhs2, ...} pentru neterminalul stanga
            for rhs in alternative:
                for i, simbol in enumerate(rhs):
                    if simbol not in g.neterminale:
                        continue
                    beta = rhs[i + 1:]
                    fb = first_secventa(beta, first, g.terminale)
                    adaugate = fb - {EPS}
                    if EPS in fb:
                        adaugate |= follow[stanga]
                    vechi = len(follow[simbol])
                    follow[simbol].update(adaugate)
                    schimbat |= len(follow[simbol]) != vechi
    return follow
