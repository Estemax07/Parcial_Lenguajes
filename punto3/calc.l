%option noyywrap

%{
#include "calc.tab.h"
#include <stdlib.h>
%}

%%
"sqrt"              { return SQRT; }
[0-9]+(\.[0-9]+)?   { yylval.num = atof(yytext); return NUMBER; }
"("                 { return LPAREN; }
")"                 { return RPAREN; }
\n                  { return EOL; }
[ \t\r]+            ;
.                   { return yytext[0]; }
%%
