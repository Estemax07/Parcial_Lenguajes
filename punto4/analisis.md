# Análisis de resultados

## Descripción
Se comparó el rendimiento del algoritmo recursivo de Euclides en C y Haskell usando tres casos de prueba con distintos tamaños de números enteros.

## Resultados obtenidos

### Caso 1
Valores usados:
- 987654321 y 123456789

Resultado del MCD:
- C: 9
- Haskell: 9

Tiempos:
- C: real 0m0.108s | user 0m0.002s | sys 0m0.003s
- Haskell: real 0m0.193s | user 0m0.006s | sys 0m0.012s

---

### Caso 2
Valores usados:
- 1234567891011 y 987654321011

Resultado del MCD:
- C: 1
- Haskell: 1

Tiempos:
- C: real 0m0.004s | user 0m0.002s | sys 0m0.002s
- Haskell: real 0m0.020s | user 0m0.004s | sys 0m0.005s

---

### Caso 3
Valores usados:
- 999999937 y 99991

Resultado del MCD:
- C: 1
- Haskell: 1

Tiempos:
- C: real 0m0.003s | user 0m0.001s | sys 0m0.001s
- Haskell: real 0m0.019s | user 0m0.004s | sys 0m0.004s

---

## Análisis
En los tres casos de prueba, ambos programas devolvieron el mismo máximo común divisor, por lo que las dos implementaciones fueron correctas.

En cuanto al rendimiento, el programa en C fue más rápido en todos los casos medidos. La diferencia es más notable en el primer caso, donde el tiempo real de Haskell fue casi el doble que el de C.

En los otros dos casos, aunque ambos tiempos fueron muy pequeños, C mantuvo tiempos menores de ejecución.

Esto es consistente con las características de cada lenguaje:
- C compila directamente a código nativo con muy poco sobrecosto.
- Haskell, aunque también compila, utiliza un runtime que puede añadir cierta carga adicional.

## Conclusión
Ambos lenguajes permiten implementar correctamente el algoritmo recursivo de Euclides y obtener resultados exactos.

Sin embargo, para esta comparación práctica, C presenta mejor rendimiento en tiempo de ejecución, mientras que Haskell ofrece una implementación más concisa y expresiva.
