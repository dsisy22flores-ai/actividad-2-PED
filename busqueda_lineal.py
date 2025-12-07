# busqueda_lineal.py

def busqueda_lineal(lista, objetivo):
    """
    Retorna el índice del objetivo en la lista o -1 si no está.
    """
    for i, valor in enumerate(lista):
        if valor == objetivo:
            return i
    return -1

# Prueba rápida
if __name__ == "__main__":
    lista = [3, 8, 2, 7, 5, 10]
    objetivo = 7
    idx = busqueda_lineal(lista, objetivo)
    if idx != -1:
        print(f"Encontrado {objetivo} en índice {idx}")
    else:
        print(f"{objetivo} no está en la lista")
