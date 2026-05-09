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

        nuevos_vecinos = []
        for (vecino, costo) in grafo[nodo]:
            if tipo == "bloqueo":
                pass  # elimina la arista
            else:
                nuevos_vecinos.append((vecino, 3))  

        grafo[nodo] = nuevos_vecinos
        incidencias_aplicadas.append((nodo, tipo))
        print(f"Incidencia '{tipo}' aplicada en nodo {nodo}\n")

    return grafo, incidencias_aplicadas