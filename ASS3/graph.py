from collections import defaultdict


class Graph:
    """Weighted undirected graph stored as an adjacency list."""

    def __init__(self): #constructor
        self.adj = defaultdict(list)

    def add_edge(self, u, v, w):
        self.adj[u].append((v, w))
        self.adj[v].append((u, w))

    def add_directed_edge(self, u, v, w):
        self.adj[u].append((v, w))
        self.adj[v]

    def neighbors(self, u):
        return self.adj[u]

    def vertices(self):
        return list(self.adj.keys())

    def __len__(self):
        return len(self.adj)