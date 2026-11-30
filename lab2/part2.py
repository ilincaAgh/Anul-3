# Partea a II-a - Analizor lexical folosind automate finite
# Presupune ca Automat este definit in automat.py (clasa realizata la partea I).
# Nu foloseste expresii regulate.

from part1 import Automat

TABEL = {
    "int": 2, "float": 3, "struct": 4, "main": 5, "return": 6,
    "if": 7, "else": 8, "while": 9, "cin": 10, "cout": 11,
    "+": 12, "-": 13, "*": 14, ",": 15, "%": 16, "<": 17,
    "!=": 18, "=": 19, "<<": 20, ">>": 21, "(": 22, ")": 23,
    ";": 24, "{": 25, "}": 26,
    "+=": 27, "++": 28
}

ID = 0
CONST = 1


def af_identificator():
    # ID o sa fie de tipul sir de caractere care incepe cu litera si poate contine litere, cifre sau underscore
    af = Automat()
    af.stari = {"q0", "q1"}
    af.stare_initiala = "q0"
    af.stari_finale = {"q1"}

    litere = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
    cifre = "0123456789"
    # primul caracter trebuie sa fie litera
    for c in litere:
        af.adauga_tranzitie("q0", c, "q1")
    for c in litere + cifre + "_": # caractere valide dupa primul caracter
        
        af.adauga_tranzitie("q1", c, "q1")
    return af


def af_intreg():
    # AF pentru numere intregi: secventa de cifre
    af = Automat()
    af.stari = {"q0", "q1", "q2"}
    af.stare_initiala = "q0"
    af.stari_finale = {"q1", "q2"}

    for c in "0123456789":
        if c != "0":
            af.adauga_tranzitie("q0", c, "q1")
        af.adauga_tranzitie("q1", c, "q1")
    af.adauga_tranzitie("q0", "0", "q2") 

    return af


def af_real():
    af = Automat()
    af.stari = {"q0", "q1", "q2", "q3"}
    af.stare_initiala = "q0"
    af.stari_finale = {"q3", "q2", "q1"}

    for c in "0123456789":
        if c != "0":
            af.adauga_tranzitie("q0", c, "q1")
        
        af.adauga_tranzitie("q1", c, "q1")
        af.adauga_tranzitie("q3", c, "q3")

    af.adauga_tranzitie("q1", ".", "q3")
    af.adauga_tranzitie("q2", ".", "q3")
    af.adauga_tranzitie("q0", "0", "q2")
    return af




AF_ID = af_identificator()
AF_INT = af_intreg()
AF_REAL = af_real()


def adauga_in_ts(ts, valoare):
    if valoare not in ts:
        ts.append(valoare)
    return ts.index(valoare)


def operator_la(text, pozitie):
    # Verificam intai atomii cu doua caractere.
    for op in ("!=", "<<", ">>", "+=", "++"):
        if text.startswith(op, pozitie): # verificam daca operatorul cu doua caractere se gaseste la pozitia curenta
            return op

    c = text[pozitie]
    if c in TABEL:
        return c
    return None


def analiza(text):
    fip = []
    ts = []
    pozitie = 0
    linie = 1

    while pozitie < len(text):
        c = text[pozitie]

        if c.isspace():
            if c == "\n":
                linie += 1
            pozitie += 1
            continue

        # Operatori, separatori si semne de punctuatie.
        op = operator_la(text, pozitie)
        if op is not None:
            fip.append((op, TABEL[op], None))
            pozitie += len(op)
            continue

        rest = text[pozitie:]

        # Cuvintele rezervate sunt recunoscute initial de AF-ul de identificatori.
        identificator = AF_ID.cel_mai_lung_prefix(rest)
        intreg = AF_INT.cel_mai_lung_prefix(rest)
        real = AF_REAL.cel_mai_lung_prefix(rest)

        candidati = []
        if identificator:
            candidati.append((identificator, "id"))
        if intreg:
            candidati.append((intreg, "const"))
        if real:
            candidati.append((real, "const"))

        if candidatI := candidati: # daca exista candidati, alegem cel mai lung prefix dintre candidati
            atom, tip = max(candidatI, key=lambda x: len(x[0]))

            if tip == "id" and atom in TABEL:
                fip.append((atom, TABEL[atom], None))
            elif tip == "id":
                poz_ts = adauga_in_ts(ts, atom)
                fip.append((atom, ID, poz_ts))
            else:
                poz_ts = adauga_in_ts(ts, atom)
                fip.append((atom, CONST, poz_ts))

            pozitie += len(atom)
            continue

        print(f"EROARE LEXICALA: '{c}' la linia {linie}")
        pozitie += 1

    return fip, ts


def afiseaza(fip, ts):
    print("\nFIP")
    print(f"{'Atom':<20} {'Cod':<5} {'Pozitie TS'}")
    for atom, cod, poz_ts in fip:
        print(f"{atom:<20} {cod:<5} {('-' if poz_ts is None else poz_ts)}")

    print("\nTS")
    for i, valoare in enumerate(ts):
        print(i, valoare)


if __name__ == "__main__":
    program = """
int main(){
    float r, arie, perimetru;
    cin>>r;
    arie = 3.14 * r * r;
    perimetru = 2 * 3.14 * r;
    cout<<arie<<perimetru;
}
"""

program_test1 = """
int main(){
    int a, b, aux;
    cin>>a>>b;

    if (a < b){
        aux = a;
        a = b;
        b = aux;
    }

    while (b != 0){
        aux = a % b;
        a = b;
        b = aux;
    }

    cout<<a;
}
"""
program_test2 = """
int main(){
    int n, i, sum, nr;
    cin>>n;
    sum=0;
    i=0;

    while (i<n){
        cin>>nr;
        sum+=nr;
        i++;
    }

    cout<<sum;
}
"""



fip, ts = analiza(program)
afiseaza(fip, ts)

fip, ts = analiza(program_test1)
afiseaza(fip, ts)

fip, ts = analiza(program_test2)
afiseaza(fip, ts)
