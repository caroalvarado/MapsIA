from ciudad import crear_ciudad
from incidencias import aplicar_incidencias
from dijkstra import obtener_dos_rutas
from visualizar import mostrar_mapa     

def mostrar_ruta(ruta, costo, numero):
    if ruta is None:
        print(f"\nRuta {numero}: No se encontró camino alternativo")
        return

    print(f"\n{'='*50}")
    print(f"  RUTA {numero}")
    print(f"{'='*50}")
    print(f"  Camino: {' → '.join(str(n) for n in ruta)}")
    print(f"  Pasos:  {len(ruta) - 1} tramos")
    print(f"  Tiempo: {costo} minutos")
    print(f"{'='*50}")

def pedir_coordenada(mensaje, filas=10, columnas=10):
    while True:
        try:
            entrada = input(mensaje)
            f, c = map(int, entrada.strip().split(","))
            if 0 <= f < filas and 0 <= c < columnas:
                return (f, c)
            else:
                print(f"Coordenadas inválidas")
        except:
            print("Formato inválido")

def main():
    print("\n" + "="*50)
    print("MAPS")
    print("="*50)

    # Crear ciudad
    grafo = crear_ciudad()

    # Incidencias
    print("\nIncidencias:")
    grafo, incidencias = aplicar_incidencias(grafo)

    # Origen y destino
    print("\nRecorrido:")
    origen  = pedir_coordenada("  Origen  (fila,columna): ")
    destino = pedir_coordenada("  Destino (fila,columna): ")

    print(f"\nRutas de {origen} → {destino}:")

    # Rutas
    ruta1, costo1, ruta2, costo2 = obtener_dos_rutas(grafo, origen, destino)

    if ruta1 is None:
        print("\nNo se encontró ningún camino, intenta de nuevo.")
        return

    # Resultados
    mostrar_ruta(ruta1, costo1, 1)
    mostrar_ruta(ruta2, costo2, 2)

    # Mapa visual                            
    mostrar_mapa(grafo, ruta1, ruta2, incidencias)

    # Resultado final
    print("\nResultado final:")
    if ruta2 is None or costo1 <= costo2:
        print(f"   Toma la Ruta 1 → {costo1} minutos")
    else:
        print(f"   Toma la Ruta 2 → {costo2} minutos")

    print()


if __name__ == "__main__":
    main()