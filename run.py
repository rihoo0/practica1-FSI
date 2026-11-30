# Search methods

import search


def mostrar(n):
    """Imprime el camino y el coste, o avisa si no hay solución."""
    if n is None:
        print("No hay camino")
    else:
        print(n.path(), n.path_cost)


ab = search.GPSProblem('A', 'B', search.romania)

print("De A a B - Anchura (Breadth First)")
n = search.breadth_first_graph_search(ab)
mostrar(n)
print("De A a B - Profundidad (Depth First)")
n = search.depth_first_graph_search(ab)
mostrar(n)
print("De A a B - Ramificacion y acotacion")
n = search.ramificacion_y_acotacion_graph_search(ab)
mostrar(n)
print("De A a B - Ramificacion y acotacion con subestimacion")
n = search.ramificacion_y_acotacion_subestimacion_graph_search(ab)
mostrar(n)

print("---------------------------------------")

ab = search.GPSProblem('O', 'E', search.romania)

print("De O a E - Anchura (Breadth First)")
n = search.breadth_first_graph_search(ab)
mostrar(n)
print("De O a E - Profundidad (Depth First)")
n = search.depth_first_graph_search(ab)
mostrar(n)
print("De O a E - Ramificacion y acotacion")
n = search.ramificacion_y_acotacion_graph_search(ab)
mostrar(n)
print("De O a E - Ramificacion y acotacion con subestimacion")
n = search.ramificacion_y_acotacion_subestimacion_graph_search(ab)
mostrar(n)

print("---------------------------------------")

ab = search.GPSProblem('G', 'Z', search.romania)

print("De G a Z - Anchura (Breadth First)")
n = search.breadth_first_graph_search(ab)
mostrar(n)
print("De G a Z - Profundidad (Depth First)")
n = search.depth_first_graph_search(ab)
mostrar(n)
print("De G a Z - Ramificacion y acotacion")
n = search.ramificacion_y_acotacion_graph_search(ab)
mostrar(n)
print("De G a Z - Ramificacion y acotacion con subestimacion")
n = search.ramificacion_y_acotacion_subestimacion_graph_search(ab)
mostrar(n)

print("---------------------------------------")

ab = search.GPSProblem('N', 'D', search.romania)

print("De N a D - Anchura (Breadth First)")
n = search.breadth_first_graph_search(ab)
mostrar(n)
print("De N a D - Profundidad (Depth First)")
n = search.depth_first_graph_search(ab)
mostrar(n)
print("De N a D - Ramificacion y acotacion")
n = search.ramificacion_y_acotacion_graph_search(ab)
mostrar(n)
print("De N a D - Ramificacion y acotacion con subestimacion")
n = search.ramificacion_y_acotacion_subestimacion_graph_search(ab)
mostrar(n)

print("---------------------------------------")

ab = search.GPSProblem('M', 'F', search.romania)

print("De M a F - Anchura (Breadth First)")
n = search.breadth_first_graph_search(ab)
mostrar(n)
print("De M a F - Profundidad (Depth First)")
n = search.depth_first_graph_search(ab)
mostrar(n)
print("De M a F - Ramificacion y acotacion")
n = search.ramificacion_y_acotacion_graph_search(ab)
mostrar(n)
print("De M a F - Ramificacion y acotacion con subestimacion")
n = search.ramificacion_y_acotacion_subestimacion_graph_search(ab)
mostrar(n)

print("---------------------------------------")

# Caso sin solución: grafo pequeño en el que C no está conectado con nada,
# así que no hay camino de A a C
sin_camino = search.UndirectedGraph(dict(A=dict(B=5), C={}))
ab = search.GPSProblem('A', 'C', sin_camino)

print("De A a C (grafo sin camino) - Anchura (Breadth First)")
n = search.breadth_first_graph_search(ab)
mostrar(n)
print("De A a C (grafo sin camino) - Profundidad (Depth First)")
n = search.depth_first_graph_search(ab)
mostrar(n)
print("De A a C (grafo sin camino) - Ramificacion y acotacion")
n = search.ramificacion_y_acotacion_graph_search(ab)
mostrar(n)
print("De A a C (grafo sin camino) - Ramificacion y acotacion con subestimacion")
n = search.ramificacion_y_acotacion_subestimacion_graph_search(ab)
mostrar(n)
