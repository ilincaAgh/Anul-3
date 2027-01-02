%option noyywrap
%option yylineno

%{

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "parser.tab.h"
%}

LITERA [A-Za-z]
CIFRA [0-9]
ID_VALID {LITERA}({LITERA}|{CIFRA}|_)*
CONST_INT {CIFRA}+

%%

"int"       { return INT; }
"main"      { return MAIN; }
"cin"       { return CIN; }
"cout"      { return COUT; }

">>"        { return RSHIFT; }
"<<"        { return LSHIFT; }

"="         { return ASSIGN; }
"+"         { return PLUS; }
"-"         { return MINUS; }
"*"         { return MUL; }

"("         { return LPAREN; }
")"         { return RPAREN; }
"{"         { return LBRACE; }
"}"         { return RBRACE; }
";"         { return SEMICOLON; }
","         { return COMMA; }

{ID_VALID}  {
                yylval.text = strdup(yytext);
                return ID;
            }

{CONST_INT} {
                yylval.number = atoi(yytext);
                return CONST;
            }

[ \t\r\n]+  { /* ignorăm spațiile și liniile noi */ }

.           {
                fprintf(
                    stderr,
                    "EROARE LEXICALA la linia %d: caracter necunoscut '%s'\n",
                    yylineno,
                    yytext
                );
                return INVALID;
            }

%%