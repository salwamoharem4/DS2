
from graph import Graph
from prim import prim
from dijkstra import dijkstra


def build_graph():
    g = Graph()

    edges = [
        ("a","b",4), ("a","h",8), ("b","c",8),
        ("b","h",11), ("c","d",7), ("c","i",2),
        ("c","f",4), ("d","e",9), ("d","f",14),
        ("e","f",10), ("f","g",2), ("g","h",1),
        ("g","i",6), ("h","i",7)
    ]

    for u, v, w in edges:
        g.add_edge(u, v, w)

    return g


def build_directed_graph():
    g = Graph()

    edges = [
        ("a","b",4), ("a","h",8), ("b","c",8),
        ("b","h",11), ("c","d",7), ("c","i",2),
        ("c","f",4), ("d","e",9), ("d","f",14),
        ("e","f",10), ("f","g",2), ("g","h",1),
        ("g","i",6), ("h","i",7)
    ]

    for u, v, w in edges:
        g.add_directed_edge(u, v, w)

    return g


def main():

    # Prim
    g = build_graph()

    mst, total = prim(g, "a")

    print("Prim's Algorithm:")
    for u, v, w in mst:
        print(f"{u} - {v}  (weight {w})")

    print("Total MST weight:", total)


    # Dijkstra
    dg = build_directed_graph()

    distances, paths = dijkstra(dg, "a")

    print("\nDijkstra's Algorithm:")

    for vertex in dg.vertices():
        print(f"Shortest distance to {vertex}: {distances[vertex]}")
        print(f"Shortest path: {' -> '.join(paths[vertex])}")
        print()


if __name__ == "__main__":
    main()
