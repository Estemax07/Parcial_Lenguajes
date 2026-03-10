import re
import sys

PIEZAS = {"p", "k", "q", "r", "b", "n", "kbp"}
OPERADORES = {"->", "x", "X"}

def tokenizar(cadena: str):
    s = cadena.strip()
    patron = re.compile(r'^(kbp|[pkqrbn])\s*(->|x|X)\s*([a-h][1-8]|[kqrbnp][1-8]?|[kqrbnp][a-z])$')
    m = patron.match(s)
    if not m:
        return None
    pieza, operador, destino = m.groups()
    return [("PIEZA", pieza), ("OPERADOR", operador), ("DESTINO", destino)]

def afd(tokens):
    estado = "q0"
    for tipo, _ in tokens:
        if estado == "q0" and tipo == "PIEZA":
            estado = "q1"
        elif estado == "q1" and tipo == "OPERADOR":
            estado = "q2"
        elif estado == "q2" and tipo == "DESTINO":
            estado = "qf"
        else:
            return False
    return estado == "qf"

def probar(cadena):
    tokens = tokenizar(cadena)
    if tokens is None:
        return False
    return afd(tokens)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        entrada = " ".join(sys.argv[1:])
        print("ACEPTA" if probar(entrada) else "NO ACEPTA")
    else:
        pruebas = [
            "p->k4",
            "kbp X qn",
            "q->a1",
            "n x h8",
            "zz->k4",
            "p=>k4",
        ]
        for p in pruebas:
            print(f"{p:12} -> {'ACEPTA' if probar(p) else 'NO ACEPTA'}")
