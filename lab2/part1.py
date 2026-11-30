class Automat:
    def __init__(self):
        self.stari=set()
        self.alfabet=set()
        self.tranzitii={}  # key: (stare_curenta, simbol), value: set de stare_urmatoare
        self.stare_initiala=None
        self.stari_finale=set() 

    def adauga_tranzitie(self, sursa, simbol, destinatie):
        cheie = (sursa, simbol)
        if cheie not in self.tranzitii:
            self.tranzitii[cheie] = set()
        self.tranzitii[cheie].add(destinatie)
        self.alfabet.add(simbol)

    def reset(self):
        self.stari.clear()
        self.alfabet.clear()
        self.tranzitii.clear()
        self.stare_initiala = None
        self.stari_finale.clear()


    def valideaza_automat(self):
        if self.stare_initiala is None:
            return False
        if not self.stari_finale:
            return False
        if self.stare_initiala not in self.stari:
            return False
        
        for (sursa, simbol), destinatii in self.tranzitii.items():
            if sursa not in self.stari:
                return False
            if simbol not in self.alfabet:
                return False
            for destinatie in destinatii:
                if destinatie not in self.stari:
                    return False

        for stare_finala in self.stari_finale:
            if stare_finala not in self.stari:
                return False
        return True

    def citeste_f(self, fisier):
     
        self.reset()
        with open(fisier, 'r') as f:
            for linie in f:
                linie = linie.strip()
                if not linie or linie.startswith('#'):
                    continue
                sursa, simbol, destinatie = linie.split()
                self.stari.add(sursa)
                if destinatie.endswith('*'):
                    destinatie = destinatie.rstrip('*')
                    self.stari_finale.add(destinatie)
                self.stari.add(destinatie)
                self.adauga_tranzitie(sursa, simbol, destinatie)
                if self.stare_initiala is None:
                    self.stare_initiala = sursa

    def citeste_de_la_tastatura(self):
        
        self.reset()
        while True:
            linie = input("Introduceți tranzitia (sursa simbol destinatie): ").strip()
            if not linie:
                break
            sursa, simbol, destinatie = linie.split()
            self.stari.add(sursa)
            if destinatie.endswith('*'):
                destinatie = destinatie.rstrip('*')
                self.stari_finale.add(destinatie)
            self.stari.add(destinatie)
            self.adauga_tranzitie(sursa, simbol, destinatie)
            if self.stare_initiala is None:
                self.stare_initiala = sursa

    def este_determinist(self):
        # e determinist daca pentru fiecare pereche (stare, simbol) exista cel mult o destinatie

        
        for (sursa, simbol), destinatii in self.tranzitii.items():
            if len(destinatii) > 1:
                return False
        return True

    def verifica_secventa(self, secventa):
        
        if not self.este_determinist():
            raise ValueError("Automatul nu este determinist.")
        if self.stare_initiala is None:
            return False
        stare_curenta = self.stare_initiala
        for simbol in secventa:
            if (stare_curenta, simbol) not in self.tranzitii:
                return False
            stare_curenta = next(iter(self.tranzitii[(stare_curenta, simbol)]))
        return stare_curenta in self.stari_finale

    
    

    def afiseaza_tranzitii(self):
        """
        Afișează toate tranzițiile automatului.
        """
        for (sursa, simbol), destinatii in self.tranzitii.items():
            for destinatie in destinatii:
                print(f"{sursa} --{simbol}--> {destinatie}")
        print()

    def afiseaza_stari(self):
        """
        Afișează toate stările automatului.
        """
        print("Stări:", ", ".join(self.stari))
        print("Stare inițială:", self.stare_initiala)
        print("Stări finale:", ", ".join(self.stari_finale))
        print()

    def afiseaza_alfabet(self):
        """
        Afișează alfabetul automatului.
        """
        print("Alfabet:", ", ".join(self.alfabet))
        print()


    def afiseaza_stare_initiala(self):
        """
        Afișează starea inițială a automatului.
        """
        print("Stare inițială:", self.stare_initiala)
        print()

    def afiseaza_stari_finale(self):
        """
        Afișează stările finale ale automatului.
        """
        print("Stări finale:", ", ".join(self.stari_finale))
        print()

    def afiseaza_automat(self):
        """
        Afișează toate informațiile despre automat.
        """
        self.afiseaza_stari()
        self.afiseaza_alfabet()
        self.afiseaza_tranzitii()
        self.afiseaza_stare_initiala()
        self.afiseaza_stari_finale()
        if self.este_determinist():
            print("Automatul este determinist.")
        else:
            print("Automatul nu este determinist.")


    def cel_mai_lung_prefix(self, secventa):
        if not self.este_determinist():
            raise ValueError("Automatul nu este determinist.")

        if self.stare_initiala is None:
            return ""

        stare_curenta = self.stare_initiala
        prefix = ""
        ultimul_prefix_acceptat = ""

        for simbol in secventa:
            if (stare_curenta, simbol) not in self.tranzitii:
                break

            stare_curenta = next(
                iter(self.tranzitii[(stare_curenta, simbol)])
            )

            prefix += simbol

            if stare_curenta in self.stari_finale:
                    ultimul_prefix_acceptat = prefix

        return ultimul_prefix_acceptat


def afiseaza_meniu():
    print("1. Citește automatul din fișier")
    print("2. Citește automatul de la tastatură")
    print("3. Afișează mulțimea stărilor")
    print("4. Afișează alfabetul")
    print("5. Afișează starea inițială")
    print("6. Afișează mulțimea stărilor finale")
    print("7. Afișează tranzițiile")
    print("8. Afișează întregul automat")
    print("9. Verifică dacă automatul este determinist")
    print("10. Verifică dacă o secvență este acceptată")
    print("11. Determină cel mai lung prefix acceptat")
    print("0. Ieșire")

def main():
    automat = None
    while True:
        afiseaza_meniu()
        optiune = input("Alege o opțiune: ")
        if optiune == "1":
            fisier = input("Introdu numele fișierului: ")
            automat = Automat()
            automat.citeste_f(fisier)
        elif optiune == "2":
            automat = Automat()
            automat.citeste_de_la_tastatura()
        elif optiune == "3":
            if automat:
                automat.afiseaza_stari()
        elif optiune == "4":
            if automat:
                automat.afiseaza_alfabet()
        elif optiune == "5":
            if automat:
                automat.afiseaza_stare_initiala()
        elif optiune == "6":
            if automat:
                automat.afiseaza_stari_finale()
        elif optiune == "7":
            if automat:
                automat.afiseaza_tranzitii()
        elif optiune == "8":
            if automat:
                automat.afiseaza_automat()
        elif optiune == "9":
            if automat:
                if automat.este_determinist():
                    print("Automatul este determinist.")
                else:
                    print("Automatul nu este determinist.")
        elif optiune == "10":
            if automat:
                secventa = input("Introdu secvența: ")
                if automat.verifica_secventa(secventa):
                    print("Secvența este acceptată.")
                else:
                    print("Secvența nu este acceptată.")
        elif optiune == "11":
            if automat:
                secventa = input("Introdu secvența: ")
                prefix = automat.cel_mai_lung_prefix(secventa)
                print("Cel mai lung prefix acceptat:", prefix)
        elif optiune == "0":
            break
        else:
            print("Opțiune invalidă.")

if __name__ == "__main__":
    main()
