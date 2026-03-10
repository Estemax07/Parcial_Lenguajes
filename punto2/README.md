# Punto 2

## Objetivo
Implementar un AFD en Python para reconocer identificadores que cumplan con la expresión regular:

[A-Za-z][A-Za-z0-9]*

## Descripción
La regla indica que:
- El primer carácter debe ser una letra.
- Los siguientes caracteres pueden ser letras o dígitos.

## Lógica del AFD
- Estado inicial: espera una letra.
- Estado de aceptación: después de leer la primera letra.
- Mientras lleguen letras o dígitos, permanece aceptando.
- Si aparece cualquier otro carácter, rechaza.

## Ejecución
```bash
python3 afd_id.py
python3 afd_id.py abc123
python3 afd_id.py 1abc
