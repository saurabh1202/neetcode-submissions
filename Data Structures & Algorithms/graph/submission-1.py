class Graph:
    
    def __init__(self):
        self.adjList = {}


    def addEdge(self, src: int, dst: int) -> None:      
        if src not in self.adjList:
            self.adjList[src] = set()
        if dst not in self.adjList:
            self.adjList[dst] = set()
        if dst not in self.adjList[src]:
            self.adjList[src].add(dst)
        print(self.adjList)

    def removeEdge(self, src: int, dst: int) -> bool:
        if src not in self.adjList or dst not in self.adjList:
            return False
        if dst in self.adjList[src]:
            self.adjList[src].discard(dst)
            print(self.adjList)
            return True
        else:
            return False

    def hasPath(self, src: int, dst: int) -> bool:
        #return False if src == 3 else True
        q = deque()
        visited = set()
        q.append(src)
        visited.add(src)

        while q:
            for i in range(len(q)):
                v = q.popleft()      
                if v == dst:
                    return True
                
                for e in self.adjList[v]:
                    if e not in visited:
                        visited.add(e)
                        q.append(e)
        return False


