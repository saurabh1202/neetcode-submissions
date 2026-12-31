class Solution:
    def topologicalSort(self, n: int, edges: List[List[int]]) -> List[int]:
        adj = defaultdict(list)
        for src, dst in edges:
            adj[src].append(dst)

        topSort = []
        visited = set()  # Visited nodes
        visiting = set() # Nodes being visited in the current DFS call (used to detect cycles)
        
        def dfs(src: int) -> bool:
            if src in visited:
                return True
            if src in visiting:
                return False  # A cycle is detected

            visiting.add(src)
            
            for neighbor in adj[src]:
                if not dfs(neighbor):
                    return False  # A cycle is detected
                
            visiting.remove(src)
            visited.add(src)
            topSort.append(src)
            
            return True  # No cycle detected

        for i in range(n):
            if not dfs(i):
                return []  # Return an empty list if a cycle is detected
        
        topSort.reverse()
        return topSort


"""class Solution:
    def topologicalSort(self, n: int, edges: List[List[int]]) -> List[int]:
        #create adjacency list
        adj = {}
        for i in range(0, n):
            adj[i] = []
        
        for u, v in edges:
            adj[u].append(v)
        
        print (adj)
        topSort = []
        visited = set()
        path = set()

        def dfs(src: int):
            if src in visited:
                if src in path:
                    return True
                return
            
            visited.add(src)
            path.add(src)
            #print("visited : ", visited)
            #print("path : ", path)
            for neighbor in adj[src]:
                if dfs(neighbor):
                    return True
            topSort.append(src)
            #print("topSort: ", topSort)
            path.remove(src)

        for i in adj:
            if dfs(i):
                return []

        topSort.reverse()
        return topSort
"""        