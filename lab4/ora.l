%{
#include <stdio.h>

#include "ora.tab.h"
%}

%option noyywrap
%option yylineno
%option nounput noinput

%%

"0"         { return ZERO; }
"1"         { return ONE; }
"2"         { return TWO; }
"3"         { return THREE; }
"4"         { return FOUR; }
"5"         { return FIVE; }
"6"         { return SIX; }
"7"         { return SEVEN; }
"8"         { return EIGHT; }
"9"         { return NINE; }

"#"         { return HASH; }

[ \t\r\n]+  { /* Spatiile albe sunt ignorate. */ }

. {
    printf(
        "EROARE LEXICALA: caracterul '%s' la linia %d\n",
        yytext,
        yylineno
    );

    return yytext[0];
}

%%