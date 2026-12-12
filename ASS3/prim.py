import heapq
def prim(graph,s):#we pass graph and starting vertex
    mst,total=[],0  #list hanhot feeha el edges ely ekhtarnaha
    visited={s} #set hanhot feeha el vertices ely already visited,bahot el bedaya keda keda fi el visited
    heap=[(w,s,v) for v,w in graph.neighbors(s)] #weight,from ,to 
    heapq.heapify(heap) #store array as min heap
    while heap and len(visited)<len(graph):
        w,u,v=heapq.heappop(heap)
        if v in visited:
            continue
        visited.add(v)
        mst.append((u,v,w)) #to put them in tuple
        total+=w
        for x,wx in graph.neighbors(v):
            if x not in visited:
                heapq.heappush(heap,(wx,v,x))
    return mst,total

#time comlexity O(ElogV)
#space complexity O(E+V)