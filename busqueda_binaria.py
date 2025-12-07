# busqueda_binaria.py

def busqueda_binaria(lista, objetivo):
    """
    Lista debe estar ordenada ascendentemente.
    Retorna el índice del objetivo o -1 si no está.
    """
    izq = 0
    der = len(lista) - 1

    while izq <= der:
        medio = (izq + der) // 2
        if lista[medio] == objetivo:
            return medio
        elif lista[medio] < objetivo:
            izq = medio + 1
        else:
            der = medio - 1

    return -1

# Prueba rápida
if __name__ == "__main__":
    lista = [1, 3, 5, 7, 9, 11]
    objetivo = 7
    idx = busqueda_binaria(lista, objetivo)
    if idx != -1:
        print(f"Encontrado {objetivo} en índice {idx}")
    else:
        print(f"{objetivo} no está en la lista")
