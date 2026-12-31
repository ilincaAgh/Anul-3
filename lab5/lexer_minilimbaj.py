"""Echivalent FIP: returneaza tipurile de tokenuri, fara Bison/Flex."""
import re

REGULI = [
    ("SPATII", r"\s+"),
    ("RSHIFT", r">>"), ("LSHIFT", r"<<"),
    ("ID", r"[A-Za-z][A-Za-z0-9_]*"),
    ("CONST", r"[0-9]+"),
    ("ASSIGN", r"="), ("PLUS", r"\+"),
    ("MINUS", r"-"), ("MUL", r"\*"),
    ("LPAREN", r"\("), ("RPAREN", r"\)"),
    ("LBRACE", r"\{"), ("RBRACE", r"\}"),
    ("SEMICOLON", r";"), ("COMMA", r","),
]
PATTERN = re.compile("|".join(f"(?P<{n}>{p})" for n, p in REGULI))
REZERVATE = {"int": "INT", "main": "MAIN", "cin": "CIN", "cout": "COUT"}


# Functie care transforma un text intr-o lista de tokenuri
def tokenize(text):
    rezultat = []
    poz = 0
    while poz < len(text):
        m = PATTERN.match(text, poz)
        if m is None:
            linie = text.count("\n", 0, poz) + 1
            raise ValueError(f"Eroare lexicala la linia {linie}: {text[poz]!r}")
        tip = m.lastgroup
        if tip != "SPATII":
            lexem = m.group()
            rezultat.append(REZERVATE.get(lexem, tip) if tip == "ID" else tip)
        poz = m.end()
    return rezultat
