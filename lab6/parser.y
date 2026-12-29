%{
#include <stdio.h>
#include <stdlib.h>

extern int yylex(void);
extern int yylineno;
extern FILE *yyin;

void yyerror(const char *mesaj);
%}

%union {
    char *text;
    int number;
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

%start program

%%

program:
    INT MAIN LPAREN RPAREN LBRACE corp_program RBRACE
;

corp_program:
    lista_declaratii lista_instructiuni
;

lista_declaratii:
      declaratie
    | lista_declaratii declaratie
;

declaratie:
    INT lista_identificatori SEMICOLON
;

lista_identificatori:
      ID
    | lista_identificatori COMMA ID
;

lista_instructiuni:
      instructiune
    | lista_instructiuni instructiune
;

instructiune:
      citire
    | scriere
    | atribuire
;

citire:
    CIN RSHIFT ID SEMICOLON
;

scriere:
    COUT LSHIFT ID SEMICOLON
;

atribuire:
    ID ASSIGN expresie SEMICOLON
;

expresie:
      expresie PLUS termen
    | expresie MINUS termen
    | termen
;

termen:
      termen MUL factor
    | factor
;

factor:
      ID
    | CONST
    | LPAREN expresie RPAREN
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

int main(int argc, char **argv)
{
    if (argc != 2) {
        fprintf(stderr, "Utilizare: %s fisier_sursa\n", argv[0]);
        return 1;
    }

    yyin = fopen(argv[1], "r");

    if (yyin == NULL) {
        perror("Nu s-a putut deschide fisierul");
        return 1;
    }

    int rezultat = yyparse();

    fclose(yyin);

    if (rezultat == 0) {
        printf("Program corect lexical si sintactic.\n");
        return 0;
    }

    printf("Program incorect.\n");
    return 1;
}