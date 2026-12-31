import argparse
from gramatica import Gramatica
from first_follow import compute_first, compute_follow
from ll1_table import build_ll1_table
from parser_ll1 import parse
from lexer_minilimbaj import tokenize


def main():
    ap = argparse.ArgumentParser(description="Analizor sintactic LL(1)")
    ap.add_argument("-g", "--gramatica", help="Fisier cu productii")
    ap.add_argument("--intrare", help="Fisier cu tokenuri sau program sursa")
    ap.add_argument("--sursa", action="store_true", help="Tokenizeaza programul din minilimbaj")
    args = ap.parse_args()
    try:
        g = Gramatica(args.gramatica)
        first = compute_first(g)
        follow = compute_follow(g, first)
        print("FIRST:")
        for n in sorted(g.neterminale):
            print(f"  {n}: {sorted(first[n])}")
        print("FOLLOW:")
        for n in sorted(g.neterminale):
            print(f"  {n}: {sorted(follow[n])}")
        tabel, conflicte = build_ll1_table(g, first, follow)
        if conflicte:
            print("Gramatica NU este LL(1). Conflicte:")
            for (n, t), p1, p2 in conflicte:
                print(f"  M[{n}, {t}]: {p1} / {p2}")
            return 1
        print("Gramatica este LL(1).")
        print("Tabel LL(1):")
        neterminale = sorted(g.neterminale)
        coloane = [
            t for t in sorted(g.terminale) + ["$"]
            if any((n, t) in tabel for n in neterminale)
        ]
        coduri_productii = {}
        for n in neterminale:
            for t in coloane:
                productie = tabel.get((n, t))
                if productie is not None and productie not in coduri_productii:
                    coduri_productii[productie] = f"P{len(coduri_productii) + 1}"

        nr_blocuri = (len(coloane) + 5) // 6
        latime_bloc, coloane_ramase = divmod(len(coloane), nr_blocuri)
        inceput = 0
        for nr_bloc in range(nr_blocuri):
            marime_bloc = latime_bloc + (nr_bloc < coloane_ramase)
            bloc = coloane[inceput:inceput + marime_bloc]
            antet = ["Neterminal"] + bloc
            randuri = [
                [n] + [
                    coduri_productii.get(tabel.get((n, t)), "")
                    for t in bloc
                ]
                for n in neterminale
            ]
            latimi = [
                max(len(rand[i]) for rand in [antet] + randuri)
                for i in range(len(antet))
            ]
            separator = "+" + "+".join(
                "-" * (latime + 2) for latime in latimi
            ) + "+"

            def afiseaza_rand(rand):
                print("| " + " | ".join(
                    valoare.ljust(latimi[i]) for i, valoare in enumerate(rand)
                ) + " |")

            print(f"Blocul {nr_bloc + 1}/{nr_blocuri}")
            print(separator)
            afiseaza_rand(antet)
            print(separator)
            for rand in randuri:
                afiseaza_rand(rand)
            print(separator)
            inceput += marime_bloc

        print("Productii:")
        for (n, rhs), cod in coduri_productii.items():
            print(f"  {cod}: {n} -> {' '.join(rhs)}")
        with open(args.intrare, encoding="utf-8") as f:
            text = f.read()
        tokenuri = tokenize(text) if args.sursa else text.split()
        print("Tokenuri:", " ".join(tokenuri))
        derivare = parse(tokenuri, g, tabel)
        print("ACCEPTAT. Productii folosite:")
        for i, (stanga, rhs) in enumerate(derivare, 1):
            print(f"{i}. {stanga} -> {' '.join(rhs)}")
        return 0
    except (ValueError, OSError) as e:
        print("EROARE:", e)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
