def crear_ciudad(filas=10, columnas=10):
    grafo = {}

    for f in range(filas):
        for c in range(columnas):
            nodo = (f, c)
            vecinos = []

            # Horizontal: un solo sentido según la fila
            if f % 2 == 0:  # fila par derecha
                if c + 1 < columnas:
                    vecinos.append(((f, c + 1), 1))
            else:            # fila impar izquierda
                if c - 1 >= 0:
                    vecinos.append(((f, c - 1), 1))

            # Vertical: doble sentido para flujo
            if f + 1 < filas:
                vecinos.append(((f + 1, c), 1))  # hacia abajo
            if f - 1 >= 0:
                vecinos.append(((f - 1, c), 1))  # hacia arriba

            grafo[nodo] = vecinos

    return grafo

#def crear_ciudad(filas=10, columnas=10):
 #   grafo = {}

   #  for f in range(filas):
     #    for c in range(columnas):
       #      nodo = (f, c)
         #    vecinos = []

           #  if f % 2 == 0:        # fila par derecha
             #    if c + 1 < columnas:
               #      vecinos.append(((f, c + 1), 1))
             #else:                
               #  if c - 1 >= 0:
                 #    vecinos.append(((f, c - 1), 1))

             #if c % 2 == 0:        # columna par baja
               #  if f + 1 < filas:
                 #    vecinos.append(((f + 1, c), 1))
             #else:                  # columna impar sube
               #  if f - 1 >= 0:
                 #    vecinos.append(((f - 1, c), 1))

             #grafo[nodo] = vecinos

     #return grafo