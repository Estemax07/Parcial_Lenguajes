import sys

def es_letra(c):
    return ('a' <= c <= 'z') or ('A' <= c <= 'Z')

def es_digito(c):
    return '0' <= c <= '9'

def afd_id(texto):
    if len(texto) == 0:
        return False

    estado = "q0"

    for caracter in texto:
        if estado == "q0":
            if es_letra(caracter):
                estado = "q1"
            else:
                return False
        elif estado == "q1":
            if es_letra(caracter) or es_digito(caracter):
                estado = "q1"
            else:
                return False

    return estado == "q1"

if __name__ == "__main__":
    if len(sys.argv) > 1:
        entrada = sys.argv[1]
        print("ACEPTE" if afd_id(entrada) else "NO ACEPTE")
    else:
        pruebas = [
            "abcde",
            "ACE123",
            "z9x8c7",
            "1abcd",
            "_var9"
        ]

        for p in pruebas:
            print(f"{p:10} -> {'ACEPTE' if afd_id(p) else 'NO ACEPTE'}")
