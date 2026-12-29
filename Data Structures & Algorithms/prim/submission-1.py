class Solution:
    def minimumSpanningTree(self, n: int, edges: List[List[int]]) -> int:
        adj = {}
        for i in range(0, n):
            adj[i] = []
        
        for u, v, w in edges:
            if (v, w) not in adj[u]:
                adj[u].append((v, w))
            if (u, w) not in adj[v]:
                adj[v].append((u, w))

        mst = []
        minHeap = []
        visited = set()
        for neighbor, weight in adj[0]:
            heapq.heappush(minHeap,(weight, 0, neighbor))
        visited.add(0)
        sum = 0
        while minHeap:
            weight, n1, n2 = heapq.heappop(minHeap)
            if n2 in visited:
                continue
            sum += weight
            visited.add(n2)
            mst.append((n1, n2))
            for neighbor, weight in adj[n2]:
                if neighbor not in visited:
                    heapq.heappush(minHeap, (weight, n2, neighbor))

        #print (mst)
        return -1 if n - len(mst) > 1 else sum
        