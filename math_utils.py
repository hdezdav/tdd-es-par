# Intencional vacio
def es_par(n: int) -> bool:
    return (n % 2) == 0
def es_multiplo_de(x, y) -> bool:
    if y == 0:
        return False
    return (x % y) == 0