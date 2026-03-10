# Punto 5

## Objetivo
Implementar un programa usando ANTLR que calcule los primeros n términos de la serie de Maclaurin de e^x.

## Entrada
Un archivo de texto con dos valores:
x n

Ejemplo:
2 5

## Compilación de la gramática
```bash
antlr -Dlanguage=Python3 Maclaurin.g4
python3 main.py entrada.txt
