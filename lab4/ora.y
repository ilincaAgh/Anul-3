%{
#include <stdio.h>
#include <stdlib.h>

extern int yylex(void);
extern int yylineno;
extern FILE *yyin;

void yyerror(const char *mesaj);

int nr_erori = 0;
%}

/* Token-uri primite de la FLEX */
%token ZERO ONE TWO THREE FOUR
%token FIVE SIX SEVEN EIGHT NINE
%token HASH

%start ora

%%

/*
 * Ora trebuie sa aiba forma:
 *
 * cifra1 cifra2 # cifra2 cifra1
 *
 * Prima cifra poate fi:
 * 0 -> ora 00-09
 * 1 -> ora 10-19
 * 2 -> ora 20-23
 */
ora:
      ZERO cifra_oglindita ZERO
    | ONE  cifra_oglindita ONE
    | TWO  cifra_0_3_oglindita TWO
    ;

/*
 * Daca prima cifra a orei este 0 sau 1,
 * a doua cifra poate fi orice cifra.
 *
 * Regula verifica in acelasi timp ca cifra
 * de dupa # este identica.
 */
cifra_oglindita:
      ZERO  HASH ZERO
    | ONE   HASH ONE
    | TWO   HASH TWO
    | THREE HASH THREE
    | FOUR  HASH FOUR
    | FIVE  HASH FIVE
    | SIX   HASH SIX
    | SEVEN HASH SEVEN
    | EIGHT HASH EIGHT
    | NINE  HASH NINE
    ;

/*
 * Daca prima cifra a orei este 2,
 * a doua cifra poate fi doar 0, 1, 2 sau 3.
 *
 * Astfel permitem numai orele:
 * 20, 21, 22 si 23.
 */
cifra_0_3_oglindita:
      ZERO  HASH ZERO
    | ONE   HASH ONE
    | TWO   HASH TWO
    | THREE HASH THREE
    ;

%%

void yyerror(const char *mesaj)
{
    fprintf(
        stderr,
        "Textul nu reprezinta o ora corecta la linia %d: %s\n",
        yylineno,
        mesaj
    );

    nr_erori++;
}

int main(int argc, char **argv)
{
    if (argc > 1) {
        yyin = fopen(argv[1], "r");

        if (yyin == NULL) {
            perror(argv[1]);
            return 1;
        }
    }

    int rezultat = yyparse();

    if (argc > 1)
        fclose(yyin);

    if (rezultat == 0 && nr_erori == 0) {
        printf("Textul reprezinta o ora corecta.\n");
        return 0;
    }

    printf("Textul nu reprezinta o ora corecta.\n");
    return 1;
}