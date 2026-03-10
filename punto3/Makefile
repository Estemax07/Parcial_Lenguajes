CC=clang
LEX=flex
YACC=bison
CFLAGS=-O2 -Wall

all: calc

calc: calc.tab.c lex.yy.c newton.o
	$(CC) $(CFLAGS) -o calc calc.tab.c lex.yy.c newton.o

calc.tab.c calc.tab.h: calc.y
	$(YACC) -d calc.y

lex.yy.c: calc.l calc.tab.h
	$(LEX) calc.l

newton.o: newton.c
	$(CC) $(CFLAGS) -c newton.c

clean:
	rm -f calc lex.yy.c calc.tab.c calc.tab.h *.o
