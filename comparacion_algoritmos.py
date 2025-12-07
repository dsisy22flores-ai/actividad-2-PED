# comparacion_algoritmos.py

import random
import time
from busqueda_lineal import busqueda_lineal
from busqueda_binaria import busqueda_binaria

def medir_tiempo(func, *args, reps=5):
    """
    Ejecuta func(*args) reps veces y retorna lista de tiempos (segundos).
    """
    tiempos = []
    for _ in range(reps):
        t0 = time.perf_counter()
        func(*args)
        t1 = time.perf_counter()
        tiempos.append(t1 - t0)
    return tiempos

def experimento(tamanos, reps=5):
    resultados = []
    for n in tamanos:
        # Lista ordenada para la binaria (y también para la lineal)
        lista = list(range(n))
        # Elegimos un objetivo para medir: usar un caso representativo (por ejemplo el último elemento para forzar peores casos en lineal)
        objetivo = n - 1

        # medir lineal
        tiempos_lineal = medir_tiempo(busqueda_lineal, lista, objetivo, reps=reps)
        promedio_lineal = sum(tiempos_lineal) / len(tiempos_lineal)

        # medir binaria
        tiempos_binaria = medir_tiempo(busqueda_binaria, lista, objetivo, reps=reps)
        promedio_binaria = sum(tiempos_binaria) / len(tiempos_binaria)

        resultados.append({
            "n": n,
            "lineal": {
                "reps": tiempos_lineal,
                "promedio": promedio_lineal
            },
            "binaria": {
                "reps": tiempos_binaria,
                "promedio": promedio_binaria
            }
        })

        print(f"n={n}: lineal avg={promedio_lineal:.6f}s, binaria avg={promedio_binaria:.6f}s")

    return resultados

if __name__ == "__main__":
    # Tamaños a probar (ajusta según tu PC; 10**6 puede tardar mucho en lineal)
    tamanos = [10**3, 10**4, 10**5]  # usa 10**6 solo si tu PC lo permite
    resultados = experimento(tamanos, reps=5)
