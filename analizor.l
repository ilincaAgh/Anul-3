%{
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "parser.tab.h"

#define COD_ID    0
#define COD_CONST 1

#define MAX_FIP 5000
#define MAX_TS  1000
#define MAX_ATOM 256

struct {
    char atom[MAX_ATOM];
    int cod;
    int poz_ts;
} fip[MAX_FIP];

int n_fip = 0;

char ts[MAX_TS][MAX_ATOM];
int n_ts = 0;

int nr_erori = 0;

int adauga_in_ts(const char *valoare)
{
    int i;

    for (i = 0; i < n_ts; i++)
        if (strcmp(ts[i], valoare) == 0)
            return i;

    if (n_ts == MAX_TS) {
        fprintf(stderr, "TS plina\n");
        exit(1);
    }

    strncpy(ts[n_ts], valoare, MAX_ATOM - 1);
    ts[n_ts][MAX_ATOM - 1] = '\0';

    return n_ts++;
}

void adauga_in_fip(const char *atom, int cod, int poz_ts)
{
    if (n_fip == MAX_FIP) {
        fprintf(stderr, "FIP plina\n");
        exit(1);
    }

    strncpy(fip[n_fip].atom, atom, MAX_ATOM - 1);
    fip[n_fip].atom[MAX_ATOM - 1] = '\0';

    fip[n_fip].cod = cod;
    fip[n_fip].poz_ts = poz_ts;

    n_fip++;
}

#define ATOM(cod_atom, token) \
    do { \
        adauga_in_fip(yytext, cod_atom, -1); \
        return token; \
    } while (0)

void afiseaza(void);
%}

%option noyywrap
%option yylineno
%option nounput noinput

LITERA   [A-Za-z]
CIFRA    [0-9]
ID_REGEX {LITERA}({LITERA}|{CIFRA}|_)*
INTREG   0|[1-9]{CIFRA}*
REAL     {INTREG}\.{CIFRA}+

%%

"int"       { ATOM(2, INT); }
"float"     { ATOM(3, FLOAT); }
"struct"    { ATOM(4, STRUCT); }
"main"      { ATOM(5, MAIN); }
"return"    { ATOM(6, RETURN); }
"if"        { ATOM(7, IF); }
"else"      { ATOM(8, ELSE); }
"while"     { ATOM(9, WHILE); }
"cin"       { ATOM(10, CIN); }
"cout"      { ATOM(11, COUT); }

"+"         { ATOM(12, PLUS); }
"-"         { ATOM(13, MINUS); }
"*"         { ATOM(14, MUL); }
","         { ATOM(15, COMMA); }
"%"         { ATOM(16, MOD); }
"<"         { ATOM(17, LT); }
"!="        { ATOM(18, NEQ); }
"="         { ATOM(19, ASSIGN); }
"<<"        { ATOM(20, LSHIFT); }
">>"        { ATOM(21, RSHIFT); }
"("         { ATOM(22, LPAREN); }
")"         { ATOM(23, RPAREN); }
";"         { ATOM(24, SEMICOLON); }
"{"         { ATOM(25, LBRACE); }
"}"         { ATOM(26, RBRACE); }
"+="        { ATOM(27, PLUS_ASSIGN); }
"++"        { ATOM(28, INCREMENT); }

{ID_REGEX} {
    int pozitie = adauga_in_ts(yytext);
    adauga_in_fip(yytext, COD_ID, pozitie);
    return ID;
}

{REAL} {
    int pozitie = adauga_in_ts(yytext);
    adauga_in_fip(yytext, COD_CONST, pozitie);
    return CONST;
}

{INTREG} {
    int pozitie = adauga_in_ts(yytext);
    adauga_in_fip(yytext, COD_CONST, pozitie);
    return CONST;
}

{CIFRA}+({LITERA}|_)({LITERA}|{CIFRA}|_)* {
    printf(
        "EROARE LEXICALA: '%s' la linia %d\n",
        yytext,
        yylineno
    );

    nr_erori++;
}

[ \t\r\n]+ {
    /* Spatiile albe sunt ignorate. */
}

. {
    printf(
        "EROARE LEXICALA: '%s' la linia %d\n",
        yytext,
        yylineno
    );

    nr_erori++;
}

%%

void afiseaza(void)
{
    int i;

    printf("\nFIP\n");
    printf("%-20s %-5s %s\n", "Atom", "Cod", "Pozitie TS");

    for (i = 0; i < n_fip; i++) {
        if (fip[i].poz_ts < 0)
            printf(
                "%-20s %-5d -\n",
                fip[i].atom,
                fip[i].cod
            );
        else
            printf(
                "%-20s %-5d %d\n",
                fip[i].atom,
                fip[i].cod,
                fip[i].poz_ts
            );
    }

    printf("\nTS\n");

    for (i = 0; i < n_ts; i++)
        printf("%d %s\n", i, ts[i]);

    printf("\nNumar erori lexicale: %d\n", nr_erori);
}