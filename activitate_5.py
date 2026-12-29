class Gramatica:
    def __init__(self):
        self.neterminale = set()
        self.terminale = set()
        self.productii = []
        self.start = None


    def citeste(self, fisier):
        with open(fisier, 'r') as f:
            self.neterminale = set(f.readline().strip().split())
            self.terminale = set(f.readline().strip().split())
            self.start = f.readline().strip()

            nr_productii = int(f.readline().strip())
            for _ in range(nr_productii):
                linie = f.readline().strip().split()

                stanga= linie[0]
                dreapta = linie[1]
                self.productii.append((stanga, dreapta))



    def afiseaza(self):
        print("Neterminale:", self.neterminale)
        print("Terminale:", self.terminale)
        print("Start:", self.start)
        print("Productii:")
        for stanga, dreapta in self.productii:
            print(f"{stanga} -> {dreapta}")


    def productii_recursive(self):
        print("Productii recursive:")
        exista = False
        for stanga, dreapta in self.productii:
            if stanga in dreapta:
                print(f"{stanga} -> {dreapta}")
                exista = True
        if not exista:
            print("Nu exista productii recursive.")


    def simboluri_neutilizabile(self):
        print("Simboluri neutilizabile:")
        
        stanga = set()
        dreapta = set()
        
        for lhs, rhs in self.productii:
                stanga.add(lhs)
        
                for simbol in rhs:
                    if simbol in self.neterminale:
                        dreapta.add(simbol)
        
        neutilizabile = dreapta - stanga
        
        if neutilizabile:
                print(neutilizabile)
        else:
                print("Nu exista simboluri neutilizabile.")
    






g = Gramatica()

g.citeste("gramatica.txt")

g.afiseaza()
g.productii_recursive()
g.simboluri_neutilizabile()