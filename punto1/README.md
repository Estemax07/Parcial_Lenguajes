# Punto 1 — AFD Movimientos de Ajedrez

## Objetivo
Implementar:
1. Expresión regular
2. Autómata Finito Determinista en Python

## Lenguaje reconocido
Formato simplificado:

pieza-operador-destino

### Piezas válidas
p k q r b n kbp

### Operadores válidos
-> x X

### Destinos válidos
- Casilla tablero: letra(a-h) + número(1-8)
- Otras abreviaturas: qn, k4, etc.

## Expresión regular usada
^(kbp|[pkqrbn])\s*(->|x|X)\s*([a-h][1-8]|[kqrbnp][1-8]?|[kqrbnp][a-z])$

## Ejemplos válidos
p->k4
kbp X qn
q->a1

## Ejemplos inválidos
zz->k4
p=>k4
