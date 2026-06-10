def mostrar_mapa(grafo, ruta1=None, ruta2=None, incidencias=None, filas=10, columnas=10):

    ruta1_set = set(ruta1) if ruta1 else set()
    ruta2_set = set(ruta2) if ruta2 else set()
    incidencias_map = {nodo: tipo for nodo, tipo in incidencias} if incidencias else {}

    origen  = ruta1[0]  if ruta1 else None
    destino = ruta1[-1] if ruta1 else None

    aristas_existentes = set()
    for nodo, vecinos in grafo.items():
        for (vecino, _) in vecinos:
            aristas_existentes.add((nodo, vecino))

    def simbolo_nodo(nodo):
        if nodo == origen:
            return " O "
        if nodo == destino:
            return " X "
        tipo = incidencias_map.get(nodo)
        if tipo == "bloqueo":
            return " B "
        if tipo == "trafico":
            return " T "
        if tipo == "radar":
            return " R "
        en1 = nodo in ruta1_set
        en2 = nodo in ruta2_set
        if en1 and en2:
            return " * "
        if en1:
            return " 1 "
        if en2:
            return " 2 "
        return "   "

    def flecha_horizontal(f, c_izq, c_der):
        nodo_izq = (f, c_izq)
        nodo_der = (f, c_der)
        if f % 2 == 0:
            if (nodo_izq, nodo_der) in aristas_existentes:
                return "──►"
            else:
                return "──╳" 
        else:
            if (nodo_der, nodo_izq) in aristas_existentes:
                return "◄──"
            else:
                return "╳──" 

    def flecha_vertical(f_arr, f_aba, c):
        """Flecha entre nodo (f_arr, c) y (f_aba, c) según la columna."""
        nodo_arr = (f_arr, c)
        nodo_aba = (f_aba, c)
        if c % 2 == 0:
            if (nodo_arr, nodo_aba) in aristas_existentes:
                return "▼"
            else:
                return "╳"
        else:
            if (nodo_aba, nodo_arr) in aristas_existentes:
                return "▲"
            else:
                return "╳"

    print()
    print("  MAPA DE LA CIUDAD")
    print("  " + "─" * 63)

    # Encabezado de columnas
    header = "       "
    for c in range(columnas):
        header += f"c{c}   "
    print(header)
    print()

    for f in range(filas):
        fila_nodos = f"  f{f}  "
        for c in range(columnas):
            nodo = (f, c)
            fila_nodos += f"[{simbolo_nodo(nodo)}]"
            if c < columnas - 1:
                fila_nodos += flecha_horizontal(f, c, c + 1)
        print(fila_nodos)

        if f < filas - 1:
            fila_vert = "       "
            for c in range(columnas):
                fila_vert += f"  {flecha_vertical(f, f + 1, c)}  "
                if c < columnas - 1:
                    fila_vert += "   "
            print(fila_vert)
            print()

    print("  " + "─" * 63)

    print()
    print("    [O] Origen      [X] Destino")
    print("    [1] Ruta 1      [2] Ruta 2      [*] Ambas rutas")
    print("    [B] Bloqueo     [T] Tráfico     [R] Radar")
    print("    ──► / ◄──  Sentido de circulación")
    print("    ──╳ / ╳──  Arista bloqueada")
    print()