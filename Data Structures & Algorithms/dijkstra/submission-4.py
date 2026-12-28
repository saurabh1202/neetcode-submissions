class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        adj = {}
        shortest = {}

        for i in range(0, n):
            adj[i] = []
            shortest[i] = -1

        for u, v, w in edges:
            adj[u].append((v, w))


        print (shortest)
        minHeap = [[0, src]]

        while minHeap:
            w1, n1 = heapq.heappop(minHeap)
            if n1 in shortest and shortest[n1] != -1:
                continue
            shortest[n1] = w1

            for n2, w2 in adj[n1]:
                if n2 in shortest and shortest[n2] == -1 :
                    heapq.heappush(minHeap, [(w1 + w2), n2])

        return shortest