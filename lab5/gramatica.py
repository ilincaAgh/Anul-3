class Gramatica:
    def __init__(self, cale):
        self.productii = {}
        self.neterminale = set()
        self.terminale = set()
        self.start = None
        linii = []
        with open(cale, encoding="utf-8") as f:
            for linie in f:
                linie = linie.split("#", 1)[0].strip()
                if linie:
                    linii.append(linie)
        for linie in linii:
            if "->" not in linie:
                raise ValueError(f"Productie invalida: {linie}")
            stanga, dreapta = map(str.strip, linie.split("->", 1))
            if not stanga or not dreapta:
                raise ValueError(f"Productie invalida: {linie}")
            if self.start is None:
                self.start = stanga
            self.neterminale.add(stanga)
            self.productii.setdefault(stanga, [])
            for alternativa in dreapta.split("|"):
                simboluri = alternativa.strip().split()
                if not simboluri or ("ε" in simboluri and simboluri != ["ε"]):
                    raise ValueError(f"Epsilon invalid in: {linie}")
                self.productii[stanga].append(simboluri)
        if not self.start:
            raise ValueError("Gramatica este goala")
        simboluri = {s for alternative in self.productii.values() for rhs in alternative for s in rhs}
        self.terminale = simboluri - self.neterminale - {"ε"}
