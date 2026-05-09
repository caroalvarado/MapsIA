import heapq

def dijkstra(grafo, origen, destino, aristas_bloqueadas=set()):
    cola = [(0, origen, [origen])]
    visitados = set()

    while cola:
        (costo, nodo_actual, camino) = heapq.heappop(cola)

        # Si ya lo visitamos, lo saltamos
        if nodo_actual in visitados:
            continue
        visitados.add(nodo_actual)

        # Si llegamos al destino, regresamos el resultado
        if nodo_actual == destino:
            return camino, costo

        # Exploramos los vecinos
        for (vecino, peso) in grafo.get(nodo_actual, []):
            arista = (nodo_actual, vecino)
            if vecino not in visitados and arista not in aristas_bloqueadas:
                heapq.heappush(cola, (costo + peso, vecino, camino + [vecino]))

    return None, float('inf')  # No se encontró camino

def obtener_dos_rutas(grafo, origen, destino):
    # Ruta 1 óptima
    ruta1, costo1 = dijkstra(grafo, origen, destino)

    if ruta1 is None:
        return None, None, None, None

    # Bloqueamos solo la primera arista de la ruta 1
    # para forzar que tome un camino diferente desde el inicio
    arista_bloqueada = set()
    if len(ruta1) >= 2:
        arista_bloqueada.add((ruta1[0], ruta1[1]))

    # Ruta 2 alternativa
    ruta2, costo2 = dijkstra(grafo, origen, destino, aristas_bloqueadas=arista_bloqueada)

    return ruta1, costo1, ruta2, costo2