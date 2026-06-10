def obtener_entrantes(grafo, nodo):
    """Regresa los nodos que tienen una arista hacia 'nodo'."""
    return [origen for origen, vecinos in grafo.items()
            if any(v == nodo for v, _ in vecinos)]


def aplicar_incidencias(grafo, filas=10, columnas=10):
    incidencias_aplicadas = []
    tipos_validos = ["bloqueo", "trafico", "radar"]

    print("\n  Ingresa 3 incidencias manualmente:")
    print("  Tipos disponibles: bloqueo, trafico, radar\n")

    for i in range(3):

        while True:
            try:
                entrada = input(f"  Incidencia {i+1} - Nodo (fila,columna): ")
                f, c = map(int, entrada.strip().split(","))
                if 0 <= f < filas and 0 <= c < columnas:
                    nodo = (f, c)
                    break
                else:
                    print(f"Fuera de rango. Usa valores entre 0 y {filas-1}")
            except:
                print("Formato inválido. Escribe así: 2,3")

        while True:
            tipo = input(f"  Incidencia {i+1} - Tipo (bloqueo/trafico/radar): ").strip().lower()
            if tipo in tipos_validos:
                break
            else:
                print("Tipo inválido. Elige: bloqueo, trafico o radar")

        # Guardar ANTES de modificar
        grafo_snapshot = {n: list(v) for n, v in grafo.items()}

        #SALIENTES
        if tipo == "bloqueo":
            grafo[nodo] = []
        else:
            grafo[nodo] = [(v, 3) for v, _ in grafo[nodo]]

        #ENTRANTES
        for origen in obtener_entrantes(grafo_snapshot, nodo):
            if tipo == "bloqueo":
                grafo[origen] = [(v, c) for v, c in grafo[origen]
                                 if v != nodo]
            else:
                grafo[origen] = [(v, 3) if v == nodo else (v, c)
                                 for v, c in grafo[origen]]

        incidencias_aplicadas.append((nodo, tipo))
        print(f"  Incidencia '{tipo}' aplicada en nodo {nodo}\n")

    return grafo, incidencias_aplicadas