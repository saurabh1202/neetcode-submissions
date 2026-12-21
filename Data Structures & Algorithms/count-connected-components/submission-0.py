class TrieNode:
    def __init__(self, n):
        self.par = {}
        self.rank = {}
        for i in range(0, n):
            self.par[i] = i
            self.rank[i] = 0

        self.components = n

    def find(self, x: int) -> int:
        p = self.par[x]
        while p != self.par[p]:
            self.par[p] = self.par[self.par[p]]
            p = self.par[p]
        return p
    
    def union(self, x: int, y: int) -> bool:
        p1, p2 = self.find(x), self.find(y)
        if p1 == p2:
            return False

        if self.rank[p2] > self.rank[p1]:
            self.par[p1] = p2
            self.rank[p2] += 1
        else:
            self.par[p2] = p1
            self.rank[p1] += 1
        self.components -= 1

        return True

class Solution:
    
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        t = TrieNode(n)
        for a, b in edges:
            res = t.union(a, b)

        return t.components
        
    

