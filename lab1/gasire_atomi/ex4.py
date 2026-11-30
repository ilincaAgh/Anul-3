import re

# Tabela actualizată cu codurile corecte și caracterele lipsă
TABEL = {
    "int": 2, "float": 3, "struct": 4, "main": 5, "return": 6,
    "if": 7, "else": 8, "while": 9, "cin": 10, "cout": 11,
    "+": 12, "-": 13, "*": 14, ",": 15, "%": 16, "<": 17,
    "!=": 18, "=": 19, "<<": 20, ">>": 21, "(": 22, ")": 23, 
    ";": 24, "{": 25, "}": 26
}

ID, CONST = 0, 1

# Expresia regulată corectată
TOKEN = re.compile(r"""
    (?P<spatiu>\s+) # Sspace + nl
  | (?P<cuvant>[A-Za-z]+)    #  litera | litera {litera} ->cuvinte
  | (?P<numar>\d+(\.\d+)?)    # Numere întregi și reale
  | (?P<op2>!=|<<|>>)                      # Operatori din 2 caractere
  | (?P<op1>[+\-*/%,<={}\(\);])            # Operatori și separatori din 1 caracter (
  | (?P<necunoscut>.)  # Orice alt caracter (Eroare lexicală)
""", re.VERBOSE)

def analiza(text):
    line_num = 1
    
    print(f"{'Atom Lexical':<20} | {'Cod'}")
    print("-" * 30)
    
    for match in TOKEN.finditer(text):
        tip = match.lastgroup # Tipul token-ului identificat (ex: spatiu, cuvant, numar, op1, op2, necunoscut)
        valoare = match.group(tip) # Valoarea token-ului identificat
        
        if tip == 'spatiu':
        
            line_num += valoare.count('\n')
            continue
            
        elif tip == 'cuvant':
            if valoare in TABEL:
                # deci daca e rezervat
                print("Cuvânt rezervat:")
                print(f"{valoare:<20} | {TABEL[valoare]}")
            else:
                # Este Identificator
                print("Identificator:")
                print(f"{valoare:<20} | {ID}")
                
        elif tip == 'numar':
            # Este Constantă
            print(f"{'CONST ' + valoare:<20} | {CONST}")
            
        elif tip == 'op1' or tip == 'op2':
            print("Operator sau separator:")
           
            print(f"{valoare:<20} | {TABEL[valoare]}")
            
        elif tip == 'necunoscut':
            
            print(f">>> EROARE LEXICALĂ: Caracter nerecunoscut '{valoare}' la linia {line_num}")




program_test = """
int main(){
    float r, arie, perimetru;
    cin>>r;
    arie = 3.14 * r * r;
    perimetru = 2 * 3.14 * r;
    cout<<arie<<perimetru;
}
"""


program_test1="""
int main(){
    int a, b, aux;
    cin>>a>>b;
    
    if (a <b){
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

program_test2= """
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
}"""

analiza(program_test)
analiza(program_test1)
analiza(program_test2)