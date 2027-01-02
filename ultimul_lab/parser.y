%{
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdarg.h>

extern int yylex(void);
extern int yylineno;
extern FILE *yyin;

void yyerror(const char *mesaj);

/* ---- NOU: date si functii pentru generarea codului ASM ---- */
#define MAX_VAR 1000
char *variabile[MAX_VAR];       /* variabilele declarate */
int nr_variabile = 0;
int nr_erori_semantice = 0;
char *cod_program = NULL;       /* codul ASM al tuturor instructiunilor */

char *genereaza(const char *format, ...);   /* ca printf, dar intoarce un sir nou */
void declara(char *nume);
void verifica(char *nume);
%}

%union {
    char *text;
    int number;
    char *cod;                  /* NOU: atributul cu codul ASM */
}

%token <text> ID
%token <number> CONST

%token INT MAIN CIN COUT
%token RSHIFT LSHIFT
%token ASSIGN PLUS MINUS MUL
%token LPAREN RPAREN
%token LBRACE RBRACE
%token SEMICOLON COMMA
%token INVALID

/* NOU: neterminalele care au atributul cod */
%type <cod> corp_program lista_instructiuni instructiune
%type <cod> citire scriere atribuire
%type <cod> expresie termen factor

%start program

%%

program:
    INT MAIN LPAREN RPAREN LBRACE corp_program RBRACE
        { cod_program = $6; }
;

corp_program:
    lista_declaratii lista_instructiuni
        { $$ = $2; }
;

lista_declaratii:
      declaratie
    | lista_declaratii declaratie
;

declaratie:
    INT lista_identificatori SEMICOLON
;

lista_identificatori:
      ID                              { declara($1); }
    | lista_identificatori COMMA ID   { declara($3); }
;

lista_instructiuni:
      instructiune                      { $$ = $1; }
    | lista_instructiuni instructiune   { $$ = genereaza("%s%s", $1, $2); }
;

instructiune:
      citire       { $$ = $1; }
    | scriere      { $$ = $1; }
    | atribuire    { $$ = $1; }
;

citire:
    CIN RSHIFT ID SEMICOLON
        {
            verifica($3);
            $$ = genereaza(
                "    ; cin >> %s\n"
                "    push dword v_%s\n"
                "    push dword format_citire\n"
                "    call _scanf\n"
                "    add esp, 4 * 2\n\n", $3, $3);
        }
;

scriere:
    COUT LSHIFT ID SEMICOLON
        {
            verifica($3);
            $$ = genereaza(
                "    ; cout << %s\n"
                "    push dword [v_%s]\n"
                "    push dword format_scriere\n"
                "    call _printf\n"
                "    add esp, 4 * 2\n\n", $3, $3);
        }
;

atribuire:
    ID ASSIGN expresie SEMICOLON
        {
            verifica($1);
            $$ = genereaza(
                "    ; %s = expresie\n"
                "%s"
                "    mov [v_%s], eax\n\n", $1, $3, $1);
        }
;

/* Conventie: dupa codul unei expresii, rezultatul ei este in EAX */
expresie:
      expresie PLUS termen
        {
            $$ = genereaza(
                "%s"
                "    push eax\n"
                "%s"
                "    mov ebx, eax\n"
                "    pop eax\n"
                "    add eax, ebx\n", $1, $3);
        }
    | expresie MINUS termen
        {
            $$ = genereaza(
                "%s"
                "    push eax\n"
                "%s"
                "    mov ebx, eax\n"
                "    pop eax\n"
                "    sub eax, ebx\n", $1, $3);
        }
    | termen    { $$ = $1; }
;

termen:
      termen MUL factor
        {
            $$ = genereaza(
                "%s"
                "    push eax\n"
                "%s"
                "    mov ebx, eax\n"
                "    pop eax\n"
                "    imul eax, ebx\n", $1, $3);
        }
    | factor    { $$ = $1; }
;

factor:
      ID
        {
            verifica($1);
            $$ = genereaza("    mov eax, [v_%s]\n", $1);
        }
    | CONST                     { $$ = genereaza("    mov eax, %d\n", $1); }
    | LPAREN expresie RPAREN    { $$ = $2; }
;

%%

void yyerror(const char *mesaj)
{
    fprintf(
        stderr,
        "EROARE SINTACTICA la linia %d: %s\n",
        yylineno,
        mesaj
    );
}

/* ---- NOU: functii pentru generarea codului ---- */

char *genereaza(const char *format, ...)
{
    va_list arg;
    int lungime;
    char *rezultat;

    va_start(arg, format);
    lungime = vsnprintf(NULL, 0, format, arg);      /* afla cat loc trebuie */
    va_end(arg);

    rezultat = malloc(lungime + 1);

    va_start(arg, format);
    vsnprintf(rezultat, lungime + 1, format, arg);  /* scrie textul */
    va_end(arg);

    return rezultat;
}

int este_declarata(char *nume)
{
    for (int i = 0; i < nr_variabile; i++)
        if (strcmp(variabile[i], nume) == 0)
            return 1;
    return 0;
}

void declara(char *nume)
{
    if (este_declarata(nume)) {
        fprintf(stderr, "EROARE SEMANTICA la linia %d: '%s' este deja declarata\n", yylineno, nume);
        nr_erori_semantice++;
    } else if (nr_variabile == MAX_VAR) {
        fprintf(stderr, "Prea multe variabile\n");
        exit(1);
    } else {
        variabile[nr_variabile++] = nume;
    }
}

void verifica(char *nume)
{
    if (!este_declarata(nume)) {
        fprintf(stderr, "EROARE SEMANTICA la linia %d: '%s' nu este declarata\n", yylineno, nume);
        nr_erori_semantice++;
    }
}

void scrie_asm(FILE *f)
{
    fprintf(f,
        "bits 32\n"
        "global _main\n"
        "extern _exit, _printf, _scanf\n\n"
        "section .data\n"
        "    format_citire db \"%%d\", 0\n"
        "    format_scriere db \"%%d\", 10, 0\n");

    for (int i = 0; i < nr_variabile; i++)
        fprintf(f, "    v_%s dd 0\n", variabile[i]);

    fprintf(f,
        "\nsection .text\n"
        "_main:\n"
        "%s"
        "    push dword 0\n"
        "    call _exit\n", cod_program);
}

int main(int argc, char **argv)
{
    if (argc != 3) {
        fprintf(stderr, "Utilizare: %s fisier_sursa fisier_asm\n", argv[0]);
        return 1;
    }

    yyin = fopen(argv[1], "r");

    if (yyin == NULL) {
        perror("Nu s-a putut deschide fisierul");
        return 1;
    }

    int rezultat = yyparse();

    fclose(yyin);

    if (rezultat == 0 && nr_erori_semantice == 0) {
        printf("Program corect lexical si sintactic.\n");

        /* NOU: scrie fisierul ASM */
        FILE *iesire = fopen(argv[2], "w");
        if (iesire == NULL) {
            perror("Nu s-a putut crea fisierul ASM");
            return 1;
        }
        scrie_asm(iesire);
        fclose(iesire);
        printf("Cod ASM generat in %s\n", argv[2]);
        return 0;
    }

    printf("Program incorect.\n");
    return 1;
}