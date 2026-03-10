import sys
from math import factorial
from antlr4 import *
from MaclaurinLexer import MaclaurinLexer
from MaclaurinParser import MaclaurinParser

def maclaurin_ex(x, n):
    suma = 0.0
    for k in range(n):
        suma += (x ** k) / factorial(k)
    return suma

def es_entero_no_negativo(texto):
    return texto.isdigit()

def main():
    if len(sys.argv) < 2:
        print("Uso: python3 main.py archivo.txt")
        return

    input_stream = FileStream(sys.argv[1])
    lexer = MaclaurinLexer(input_stream)
    stream = CommonTokenStream(lexer)
    parser = MaclaurinParser(stream)
    parser.prog()

    if parser.getNumberOfSyntaxErrors() > 0:
        print("Entrada inválida")
        return

    with open(sys.argv[1], "r", encoding="utf-8") as f:
        contenido = f.read().strip().split()

    if len(contenido) != 2:
        print("Entrada inválida")
        return

    x_texto = contenido[0]
    n_texto = contenido[1]

    if not es_entero_no_negativo(n_texto):
        print("El segundo valor debe ser un entero no negativo")
        return

    x = float(x_texto)
    n = int(n_texto)

    resultado = maclaurin_ex(x, n)

    print(f"x = {x}")
    print(f"n = {n}")
    print(f"Aproximación de e^x con {n} términos: {resultado}")

if __name__ == "__main__":
    main()
