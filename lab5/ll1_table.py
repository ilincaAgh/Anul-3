from first_follow import EPS, first_secventa


def build_ll1_table(g, first, follow):
    tabel = {}
    conflicte = []
    for stanga, alternative in g.productii.items():
        for rhs in alternative:
            predict = first_secventa(rhs, first, g.terminale)
            coloane = predict - {EPS}
            if EPS in predict:
                coloane |= follow[stanga]
            for token in sorted(coloane):
                cheie = (stanga, token)
                productie = (stanga, tuple(rhs))
                if cheie in tabel and tabel[cheie] != productie:
                    conflicte.append((cheie, tabel[cheie], productie))
                else:
                    tabel[cheie] = productie
    return tabel, conflicte
