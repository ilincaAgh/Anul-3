%{
#include <stdio.h>
#include <stdlib.h>

extern int yylex(void); 
extern int yylineno;
extern FILE *yyin;

void yyerror(const char *mesaj);

int nr_erori_sintactice = 0;
%}

/* Token-urile primite de la FLEX */
%token ID CONST

%token INT FLOAT STRUCT MAIN RETURN
%token IF ELSE WHILE
%token CIN COUT

%token PLUS MINUS MUL MOD
%token LT NEQ ASSIGN
%token LSHIFT RSHIFT

%token LPAREN RPAREN
%token SEMICOLON COMMA
%token LBRACE RBRACE

%token PLUS_ASSIGN INCREMENT

/*
 * Precedenta operatorilor.
 * Operatorii de mai jos au precedenta din ce in ce mai mare.
 */
%nonassoc LOWER_THAN_ELSE
%nonassoc ELSE

%left LT NEQ
%left PLUS MINUS
%left MUL MOD

%start program

%%

program:
      declaratii_globale INT MAIN LPAREN RPAREN bloc
    ;

declaratii_globale:
      /* epsilon */
    | declaratii_globale declaratie
    | declaratii_globale declaratie_structura
    ;

declaratie_structura:
      STRUCT ID LBRACE lista_declaratii RBRACE SEMICOLON
    ;

lista_declaratii:
      declaratie
    | lista_declaratii declaratie
    ;

tip:
      INT
    | FLOAT
    ;

declaratie:
      tip lista_identificatori SEMICOLON
    ;

lista_identificatori:
      ID
    | lista_identificatori COMMA ID
    ;

bloc:
      LBRACE lista_instructiuni RBRACE
    ;

lista_instructiuni:
      /* epsilon */
    | lista_instructiuni instructiune
    ;

instructiune:
      declaratie
    | atribuire SEMICOLON
    | incrementare SEMICOLON
    | citire SEMICOLON
    | afisare SEMICOLON
    | instructiune_if
    | instructiune_while
    | instructiune_return SEMICOLON
    | bloc
    ;

atribuire:
      ID ASSIGN expresie
    | ID PLUS_ASSIGN expresie
    ;

incrementare:
      ID INCREMENT
    ;

citire:
      CIN lista_citire
    ;

lista_citire:
      RSHIFT ID
    | lista_citire RSHIFT ID
    ;

afisare:
      COUT lista_afisare
    ;

lista_afisare:
      LSHIFT expresie
    | lista_afisare LSHIFT expresie
    ;

instructiune_if:
      IF LPAREN conditie RPAREN instructiune
        %prec LOWER_THAN_ELSE
    | IF LPAREN conditie RPAREN instructiune ELSE instructiune
    ;

instructiune_while:
      WHILE LPAREN conditie RPAREN instructiune
    ;

instructiune_return:
      RETURN expresie
    ;

conditie:
      expresie LT expresie
    | expresie NEQ expresie
    ;

expresie:
      expresie PLUS termen
    | expresie MINUS termen
    | termen
    ;

termen:
      termen MUL factor
    | termen MOD factor
    | factor
    ;

factor:
      ID
    | CONST
    | LPAREN expresie RPAREN
    | MINUS factor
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

    nr_erori_sintactice++;
}

int main(int argc, char **argv)
{
    if (argc > 1) {
        yyin = fopen(argv[1], "r");

        if (!yyin) {
            perror(argv[1]);
            return 1;
        }
    }

    int rezultat = yyparse();

    if (argc > 1)
        fclose(yyin);

    if (rezultat == 0 && nr_erori_sintactice == 0) {
        printf("Programul este corect sintactic.\n");
        return 0;
    }

    printf(
        "Programul nu este corect sintactic. "
        "Numar erori: %d\n",
        nr_erori_sintactice
    );

    return 1;
}
