%{
#include <stdio.h>
#include <stdlib.h>

double mi_sqrt(double x);
int yylex(void);
void yyerror(const char *s);
%}

%union {
    double num;
}

%token SQRT LPAREN RPAREN EOL
%token <num> NUMBER
%type <num> expr

%%

input:
      /* vacío */
    | input line
    ;

line:
      expr EOL
      {
          printf("Resultado: %.10f\n", $1);
      }
    | EOL
    ;

expr:
      SQRT LPAREN NUMBER RPAREN
      {
          if ($3 < 0) {
              printf("Error: no existe raíz real para %.10f\n", $3);
              $$ = 0.0;
          } else {
              $$ = mi_sqrt($3);
          }
      }
    ;

%%

void yyerror(const char *s) {
    fprintf(stderr, "Expresión no válida. Use formato sqrt(numero)\n");
}

int main(void) {
    return yyparse();
}
