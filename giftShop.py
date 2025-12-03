def es_invalido(numero: int) -> bool:
    s = str(numero)
    # Si len es impar no puede ser reptido 1-1 len 2 | 121 len 3 
    if len(s) % 2 != 0:
        return False
    mitad = len(s) // 2 
    primera = s[:mitad]      # primera mitadd
    segunda = s[mitad:]      # segunda mitad

    return primera == segunda

def suma_invalidos_en_rango(a: int, b: int) -> int:
    if a > b: return 0
    valor_actual = a if es_invalido(a) else 0
    return valor_actual + suma_invalidos_en_rango(a+1, b)

def suma_total_rangos(rangos: list[tuple[int, int]]) -> int:
    match rangos:
        case []:                # mi caso base es la lista vacia
            return 0
        case [(inicio, fin), *rs]:      # el caso recursivo suma un id invalido y llama recursivamente
            suma_este = suma_invalidos_en_rango(inicio, fin)
            return suma_este + suma_total_rangos(rs)

def main():
    # ejemplos del ejercicio deberia dar 1227775554
    rangos_ejemplo = [
        (11, 22),(95, 115),(998, 1012),(1188511880, 1188511890),(222220, 222224),(1698522, 1698528),(446443, 446449),
        (38593856, 38593862),(565653, 565659),(824824821, 824824827),(2121211218, 2121211224),
        ]

    total = suma_total_rangos(rangos_ejemplo)
    print("La suma es", total)

if __name__ == "__main__":
    main()
















