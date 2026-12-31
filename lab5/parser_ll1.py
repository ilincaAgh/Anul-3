from first_follow import EPS, END

# Functie care realizeaza analiza sintactica LL(1) pentru o lista de tokenuri folosind un tabel LL(1)
def parse(tokenuri, g, tabel):
    stiva = [END, g.start]
    intrare = list(tokenuri) + [END]
    poz = 0
    productii = []
    while stiva:
        top = stiva.pop()
        curent = intrare[poz] if poz < len(intrare) else None
        if top == END:
            if curent == END and poz == len(intrare) - 1:
                return productii
            raise ValueError(f"Tokenuri suplimentare la pozitia {poz + 1}: {curent}")
        if top in g.terminale:
            if top != curent:
                raise ValueError(f"Pozitia {poz + 1}: asteptat {top}, primit {curent}")
            poz += 1
        else:
            productie = tabel.get((top, curent))
            if productie is None:
                asteptate = sorted(t for (n, t) in tabel if n == top)
                raise ValueError(f"Pozitia {poz + 1}: primit {curent}, la {top} se asteapta {asteptate}")
            productii.append(productie)
            _, rhs = productie
            for simbol in reversed(rhs):
                if simbol != EPS:
                    stiva.append(simbol)
    raise ValueError("Analiza s-a terminat fara marcaj de sfarsit")
