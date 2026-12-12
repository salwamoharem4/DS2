
import heapq

def dijkstra(graph, start):
    distances = {v: float('inf') for v in graph.vertices()} #ba-initiallize el start distance be infinity
    previous = {v: None for v in graph.vertices()} #ba-initiallize el previous node be none

    distances[start] = 0 #el distance betaaet el start be 0

    pq = [(0, start)]

    while pq: #tool ma el pq msh fadya
        current_dist, u = heapq.heappop(pq)

        if current_dist > distances[u]:
            continue

        for v, weight in graph.neighbors(u): #bahseb el distance le kol el neighbors betaaet el vertex ely ana waafa aandha
            new_dist = current_dist + weight

            if new_dist < distances[v]: #bakaren el distance el gdeeda bel adeema
                distances[v] = new_dist
                previous[v] = u

                heapq.heappush(pq, (new_dist, v)) #ba-add el vertex lel pq bel distance el gedeeda

    paths = {} #dictionary fady ba-store fih el shortest path le kol vertex

    for v in graph.vertices():
        path = []
        current = v #el vertex ely aayza awsalaha

        while current is not None:
            path.append(current)
            current = previous[current] #keda bakhazen bel aaks

        path.reverse() #baamel reverse aashan yebaa from start to end

        if distances[v] == float('inf'): #law el vertex maadrsh awsalha mn el start bakhaly el path betaaha fady
            paths[v] = []
        else:
            paths[v] = path

    return distances, paths
